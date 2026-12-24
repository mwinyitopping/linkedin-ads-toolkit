"""Run with: python3 tests/test_toolkit.py"""
import csv
import re
import subprocess
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARED, EXAMPLES, SKILLS = ROOT / "shared", ROOT / "examples", ROOT / "skills"
sys.path.insert(0, str(SHARED))
sys.dont_write_bytecode = True
import audit  # noqa: E402
import export  # noqa: E402
from growth_common import poisson_range  # noqa: E402


def run(script, *args, ok=True):
    done = subprocess.run([sys.executable, "-B", str(SHARED / script), *map(str, args)], capture_output=True, text=True)
    if ok:
        assert done.returncode == 0, done.stderr + done.stdout
    return done.stdout + done.stderr


class Files(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.dir = Path(self.folder.name)

    def tearDown(self):
        self.folder.cleanup()

    def write(self, name, rows):
        with open(self.dir / name, "w", newline="", encoding="utf-8") as handle:
            csv.writer(handle).writerows(rows)
        return self.dir / name

    def spend(self, per_day, first=date(2027, 2, 1), last=date(2027, 3, 16), name="A"):
        days = [first + timedelta(i) for i in range((last - first).days + 1)]
        return self.write("spend.csv", [["date", "campaign", "spend"]] + [[d, name, per_day(d)] for d in days])

    def pace(self, spend, plan):
        plan = self.write("plan.csv", [["ad_set", "budget", "daily", "locked"]] + plan)
        return run("pace.py", spend, plan, "--start", "2027-03-01", "--end", "2027-03-31")


class Pacing(Files):
    def row(self, text, name="A"):
        return next(line.split() for line in text.splitlines() if line.startswith(name + " "))

    def test_even_spend_uses_a_plain_average(self):
        row = self.row(self.pace(self.spend(lambda d: 100), [["A", 3100, "", ""]]))
        self.assertEqual(row[1], "1,600")
        self.assertEqual(row[3], "3,100")
        self.assertEqual(row[6], "100")

    def test_weekday_setting_makes_up_for_empty_weekends(self):
        # 12 weekdays to the 16th at 100. 11 weekdays and 4 weekend days are left.
        text = self.pace(self.spend(lambda d: 100 if d.weekday() < 5 else 0), [["A", 2300, "", ""]])
        row = self.row(text)
        self.assertEqual(row[1], "1,200")
        self.assertEqual(row[6], "100")            # 1,100 / 11 weekdays, not 1,100 / 15 days
        self.assertIn("73.33", text)
        self.assertEqual(row[7], "1,700")          # 17 to 23 March has 5 weekdays

    def test_new_setting_lands_on_budget(self):
        quiet = {5: 0.3, 6: 0.25}
        text = self.pace(self.spend(lambda d: 80 * quiet.get(d.weekday(), 1)), [["A", 2500, "", ""]])
        row = self.row(text)
        setting = float(row[6])
        left = [date(2027, 3, 17) + timedelta(i) for i in range(15)]
        lands = float(row[1].replace(",", "")) + sum(setting * quiet.get(d.weekday(), 1) for d in left)
        self.assertAlmostEqual(lands, 2500, delta=25)
        self.assertLessEqual(lands, 2505)

    def test_locked_overspent_and_underused(self):
        self.assertIn("locked", self.pace(self.spend(lambda d: 100), [["A", 2000, "", "yes"]]))
        self.assertIn("pause", self.pace(self.spend(lambda d: 100), [["A", 1500, "", ""]]))
        text = self.pace(self.spend(lambda d: 40), [["A", 3000, 100, ""]])
        self.assertIn("hold", text)
        self.assertIn("Raising the budget will not help", text)

    def test_empty_weekends_are_not_called_underuse(self):
        text = self.pace(self.spend(lambda d: 100 if d.weekday() < 5 else 0), [["A", 2300, 100, ""]])
        self.assertNotIn("Raising the budget", text)

    def test_wrong_name_is_an_error(self):
        self.assertIn("No spend found", self.pace_fail())

    def pace_fail(self):
        plan = self.write("plan.csv", [["ad_set", "budget"], ["B", 100]])
        return run("pace.py", self.spend(lambda d: 1), plan, "--start", "2027-03-01", "--end", "2027-03-31", ok=False)


class Export(Files):
    def test_old_and_new_level_names(self):
        self.assertEqual(export.levels(["Campaign Group Name", "Campaign Name"])[:2], (1, 0))
        self.assertEqual(export.levels(["Campaign Name", "Ad Set Name"])[:2], (1, 0))
        self.assertIn("can be", export.levels(["Campaign Name"])[2])

    def test_reads_utf16_tabs_preamble_and_totals(self):
        path = self.dir / "e.csv"
        path.write_text("Report\n\nStart Date (in UTC)\tCampaign Group Name\tCampaign Name\tTotal Spent (EUR)\tLeads\n"
                        + "".join(f"2027-03-{d:02}\tG\tA\t1,000.50\t2\n" for d in range(1, 6)) + "Total\t\t\t5,002.50\t10\n", encoding="utf-16")
        run("export.py", path, "--out", self.dir / "s.csv")
        rows = list(csv.DictReader((self.dir / "s.csv").read_text(encoding="utf-8").splitlines()))
        self.assertEqual(len(rows), 5)
        self.assertEqual(sum(float(r["spend"]) for r in rows), 5002.5)
        self.assertEqual(rows[0]["currency"], "EUR")

    def test_refuses_to_guess(self):
        head = ["Date", "Ad Set Name", "Total Spent", "Leads", "Conversions"]
        both = self.write("b.csv", [head, ["2027-03-01", "A", 5, 1, 1]])
        self.assertIn("never add them", run("export.py", both, "--out", self.dir / "o.csv", ok=False))
        unclear = self.write("d.csv", [head[:4], ["03/04/2027", "A", 5, 1]])
        self.assertIn("month first or day first", run("export.py", unclear, "--out", self.dir / "o.csv", ok=False))

    def test_append_never_counts_a_day_twice(self):
        out = self.dir / "s.csv"
        run("export.py", EXAMPLES / "b2b/export.csv", "--out", out)
        before = out.read_text()
        self.assertIn("Nothing was written", run("export.py", EXAMPLES / "b2b/export.csv", "--out", out, "--append", ok=False))
        self.assertEqual(before, out.read_text())


class Money(Files):
    def test_exact_poisson_range(self):
        low, high = poisson_range(10, 0.8)
        self.assertAlmostEqual(low, 6.2213, places=3)
        self.assertAlmostEqual(high, 15.4066, places=3)

    def test_verdicts(self):
        self.assertEqual(audit.verdict(1000, 0, 500)[2], "cannot tell yet")
        self.assertEqual(audit.verdict(10000, 0, 500)[2], "over the limit")
        self.assertEqual(audit.verdict(1000, 100, 500)[2], "under the limit")

    def test_audit_uses_qualified_leads_and_leaves_awareness_out(self):
        text = run("audit.py", EXAMPLES / "b2b/export.csv", "--max-cost", 700, "--crm", EXAMPLES / "b2b/crm.csv")
        self.assertIn("Not judged on qualified: ThoughtLeader", text)
        self.assertIn("80% range", text)
        self.assertRegex(text, r"Ebook \| US\s+4,279\s+4\s+1,070")

    def test_budget(self):
        text = run("budget.py", "limit", "--deal", 12000, "--margin", 0.75, "--close-rate", 0.06, "--keep", 0.5)
        self.assertIn("Most you can pay for a lead: 270", text)
        text = run("budget.py", "step", "--spend", 6000, "--results", 40, "--to", 9000, "--max-cost", 200)
        self.assertIn("at least 15 more", text)
        self.assertIn("10 USD daily minimum", run("budget.py", "plan", "--monthly", 600, "--cost-per-result", 50, "--ad-sets", 3))

    def test_lift(self):
        text = run("lift.py", "read", "--test", 600, 41, "--held", 600, 27, "--spend", 24000, "--value", 9000)
        self.assertIn("Extra results from ads: 14", text)
        self.assertIn("not clear", text)
        self.assertIn("past 100%", run("lift.py", "size", "--units", 100, "--rate", 0.9, "--lift", 0.5, ok=False))


class Lists(Files):
    def test_company_list(self):
        text = run("check_list.py", EXAMPLES / "b2b/accounts.csv", "--customers", EXAMPLES / "b2b/customers.csv",
                   "--out", self.dir / "clean.csv")
        self.assertIn("127 rows in, 114 companies left", text)
        self.assertEqual(len((self.dir / "clean.csv").read_text().splitlines()), 115)

    def test_names(self):
        good = self.dir / "n.txt"
        good.write_text("Image | LeadForm | Prospecting | US\nVideo | Views | Retargeting | GB | TEST | Hook | 202703\n")
        self.assertIn("2 of 2", run("names.py", good))
        good.write_text("CTV | Conversions | Prospecting | US\nImage | LeadForm | X | UK\nThoughtLeader | LeadForm | X | US\n")
        text = run("names.py", good, ok=False)
        self.assertIn("0 of 3", text)
        self.assertIn("use GB", text)

    def test_ad_lengths(self):
        ads = self.write("ads.csv", [["format", "field", "text"], ["text", "headline", "x" * 25], ["text", "headline", "y" * 26],
                                     ["video", "intro", "z" * 600]])
        text = run("check_ads.py", ads, ok=False)
        self.assertIn("TOO LONG by 1", text)
        self.assertIn("1 over a limit", text)


class Package(unittest.TestCase):
    def test_every_skill_is_complete(self):
        folders = [f for f in SKILLS.iterdir() if f.is_dir()]
        self.assertEqual(len(folders), 16)
        for folder in folders:
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"\nname: {folder.name}\n", text)
            description = re.search(r'^description: "([^"]+)"$', text, re.M).group(1)
            self.assertLess(len(description), 1024)
            self.assertNotRegex(description, r"[<>]")
            self.assertLess(len(text.split()), 1000)
            for path in re.findall(r"(?:scripts|references)/[\w-]+\.\w+", text):
                self.assertTrue((folder / path).exists(), f"{folder.name} misses {path}")

    def test_campaign_id_page(self):
        text = (ROOT / "shared/campaign-id.md").read_text(encoding="utf-8")
        for name in ("linkedin-conversion-tracking", "linkedin-campaign-naming"):
            self.assertEqual((ROOT / "skills" / name / "references/campaign-id.md").read_text(encoding="utf-8"), text, name)

    def test_form_tools_copy_and_sources(self):
        """The guide sits in the tracking skill, and its links are the tools' and platforms' own pages."""
        import re
        text = (ROOT / "shared/form-tools.md").read_text(encoding="utf-8")
        self.assertEqual((ROOT / "skills/linkedin-conversion-tracking/references/form-tools.md").read_text(encoding="utf-8"), text)
        own = ("google.com", "linkedin.com", "facebook.com", "hubspot.com", "typeform.com", "calendly.com",
               "contactform7.com", "wpforms.com", "wordpress.org", "adobe.com",
               "microsoft.com", "zapier.com")
        for host in re.findall(r"\]\(https://([^/)]+)", text):
            self.assertTrue(host.endswith(own), host)

    def test_gemini_and_copilot_zips(self):
        """Both apps want SKILL.md at the top level of the ZIP."""
        import zipfile
        root = Path(ROOT)
        for skill in root.glob("skills/*/SKILL.md"):
            self.assertLess(len(skill.read_text(encoding="utf-8")), 20000, skill)
            with zipfile.ZipFile(root / "downloads/gemini-copilot" / f"{skill.parent.name}.zip") as archive:
                self.assertEqual(archive.read("SKILL.md"), skill.read_bytes())

    def test_business_file(self):
        """Every skill reads the business file with the same words, and only the setup skill writes it."""
        lines = set()
        for path in ROOT.glob("skills/*/SKILL.md"):
            text = path.read_text(encoding="utf-8")
            if path.parent.name == "business-setup":
                self.assertEqual([p.name for p in path.parent.iterdir()], ["SKILL.md"])
                continue
            found = [line for line in text.split("\n") if "about-business.md" in line]
            self.assertEqual(len(found), 1, path)
            self.assertLess(text.index(found[0]), text.index("\n## "), path)
            lines.add(found[0])
        self.assertEqual(len(lines), 1)

    def test_copies_match_shared(self):
        for copy in SKILLS.glob("*/*/*"):
            if copy.is_file() and copy.suffix in (".py", ".md"):
                self.assertEqual(copy.read_bytes(), (SHARED / copy.name).read_bytes(), str(copy))

    def test_scripts_run_from_each_skill(self):
        for script in SKILLS.glob("*/scripts/*.py"):
            if script.name != "growth_common.py":
                done = subprocess.run([sys.executable, "-B", str(script), "--help"], capture_output=True, text=True)
                self.assertIn(done.returncode, (0, 1), str(script))
                self.assertNotIn("Traceback", done.stderr, str(script))

    def test_example_commands_in_skills_run(self):
        for skill in SKILLS.iterdir():
            text = (skill / "SKILL.md").read_text(encoding="utf-8")
            for line in re.findall(r"^python3 SKILL/scripts/((?:budget|lift)\.py .+)$", text, re.M):
                run(*line.split())

    def test_downloads_are_current(self):
        done = subprocess.run([sys.executable, "-B", str(ROOT / "build-zips.py"), "--check"], capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stderr)

    def test_links_in_readme_exist(self):
        text = (ROOT / "README.md").read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#:]+)\)", text):
            self.assertTrue((ROOT / path).exists(), path)
        for name in re.findall(r"raw/main/(downloads/[\w-]+\.zip)", text):
            self.assertTrue((ROOT / name).exists(), name)

    def test_no_dashes_and_sourced_facts(self):
        for path in ROOT.rglob("*.md"):
            text = re.sub(r"```.*?```|`[^`]*`", "", path.read_text(encoding="utf-8"), flags=re.S)
            self.assertNotRegex(text, "[\u2013\u2014]", str(path))
        links = re.findall(r"\]\((https://[^)]+)\)", (SHARED / "linkedin-facts.md").read_text(encoding="utf-8"))
        for link in links:
            self.assertRegex(link, r"^https://((business|news|www)\.linkedin\.com|learn\.microsoft\.com/en-us/linkedin)/")


if __name__ == "__main__":
    unittest.main()
