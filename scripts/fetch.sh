#!/bin/sh
# Download the ElectIt report files (gzip + base85 inside JSON) into archive/.
set -e
cd "$(dirname "$0")/.."
base=https://gking.harvard.edu/electit/qoi
ua="DataHub-Commons/1.0 (+https://datahub.io/core/us-congress-election-forecasts)"
curl -fsSL -A "$ua" "$base/index.json" -o archive/index.json
for f in election_reports candidate_effects district_reports_one_election_ahead; do
  curl -fsSL -A "$ua" "$base/$f.csv.json" -o "archive/$f.csv.json"
done
for i in 1 2 3 4 5 6; do
  curl -fsSL -A "$ua" "$base/district_reports_one_election_ahead.csv.part$i.txt" -o "archive/district_reports_one_election_ahead.csv.part$i.txt"
done
curl -fsSL -A "$ua" https://gking.harvard.edu/electit/ -o archive/electit-page.html
