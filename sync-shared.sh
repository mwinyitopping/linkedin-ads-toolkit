#!/bin/sh
# Copies shared files into each skill, so every skill works alone. Edit shared/, then run this.
set -e
cd "$(dirname "$0")"
for skill in skills/*/; do
  [ "$skill" = skills/business-setup/ ] && continue  # it needs no shared files
  mkdir -p "${skill}references" "${skill}scripts"
  cp shared/linkedin-facts.md shared/b2b-b2c.md shared/evidence-and-risk.md "${skill}references/"
  cp shared/growth_log.py shared/growth_common.py "${skill}scripts/"
done
give() {
  file=$1; shift
  for name in "$@"; do cp "shared/$file" "skills/$name/scripts/"; done
}
give audit.py linkedin-lead-forms linkedin-bidding-budget linkedin-pacing linkedin-ads-audit
give budget.py linkedin-ads-strategy linkedin-audience-builder linkedin-abm-planner linkedin-video-ctv linkedin-event-ads linkedin-bidding-budget linkedin-ads-audit
give check_ads.py linkedin-ad-copy linkedin-lead-forms linkedin-messaging-ads linkedin-event-ads
give check_list.py linkedin-audience-builder linkedin-abm-planner
give export.py linkedin-lead-forms linkedin-bidding-budget linkedin-pacing linkedin-ads-audit
give lift.py linkedin-abm-planner linkedin-incrementality-test
give names.py linkedin-campaign-naming
give pace.py linkedin-pacing
for name in linkedin-ads-strategy linkedin-ad-copy linkedin-lead-forms linkedin-messaging-ads linkedin-video-ctv linkedin-event-ads; do
  cp shared/ad-specs.md "skills/$name/references/"
done
cp shared/form-tools.md skills/linkedin-conversion-tracking/references/
for name in linkedin-conversion-tracking linkedin-campaign-naming; do
  cp shared/campaign-id.md "skills/$name/references/"
done
