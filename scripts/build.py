"""Build data/*.csv from the ElectIt files in archive/ (run scripts/fetch.sh first).

Decodes each file (base85 then gzip), renames the columns to readable names,
drops two undocumented columns and the blank crps column, and derives the
wrong-calls table from the race forecasts.
"""
import base64, csv, gzip, io, json, os
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A = os.path.join(ROOT, "archive")
D = os.path.join(ROOT, "data")


def decode(name):
    if name.startswith("district"):
        parts = json.load(open(os.path.join(A, name + ".json")))["split"]
        blob = "".join(open(os.path.join(A, os.path.basename(p))).read() for p in parts)
        obj = json.loads(blob)
    else:
        obj = json.load(open(os.path.join(A, name + ".json")))
    assert obj["gz"].startswith("b85:")
    text = gzip.decompress(base64.b85decode(obj["gz"][4:])).decode("utf-8")
    return list(csv.DictReader(io.StringIO(text)))


def write(path, fields, rows):
    with open(os.path.join(D, path), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(fields)
        w.writerows(rows)
    print(path, len(rows))


def num(v):
    # keep the authors' values; normalise nan to blank
    return "" if v.lower() in ("nan", "") else v


# 1. Accuracy by year
REPORT = [
    ("kind", "forecast_type"), ("model", "model"), ("chamber", "chamber"), ("Year", "year"),
    ("races", "races_included"), ("n_elections", "races"), ("n_excluded_nan", "races_excluded"),
    ("rmse", "rmse"), ("map", "mean_absolute_error"), ("r2", "r_squared"),
    ("mean_sd", "mean_forecast_sd"), ("predictive.bias", "bias"),
    ("NCI_99999", "outside_99_999_interval"), ("NCI_9999", "outside_99_99_interval"),
    ("NCI_99", "outside_99_interval"), ("NCI_95", "outside_95_interval"),
    ("NCI_90", "outside_90_interval"), ("NCI_80", "outside_80_interval"),
    ("NCI_66", "outside_66_interval"), ("NCI_50", "outside_50_interval"),
    ("coverage_95_CI", "share_inside_95_interval"), ("coverage_80_CI", "share_inside_80_interval"),
    ("coverage_50_CI", "share_inside_50_interval"),
    ("E.inc.d", "expected_dem_incumbent_defeats"), ("inc.d", "dem_incumbent_defeats"),
    ("E.inc.r", "expected_rep_incumbent_defeats"), ("inc.r", "rep_incumbent_defeats"),
    ("p.obsv", "p_outside_99_99_interval"),
    ("E.lose.prob", "mean_incumbent_party_loss_probability"),
    ("E.comp.prob", "mean_close_race_probability"),
]
rep = decode("election_reports.csv")
rep.sort(key=lambda r: (r["chamber"], int(r["Year"]), r["kind"], r["model"], r["races"]))
write("forecast-accuracy-by-year.csv", [b for _, b in REPORT],
      [[num(r[a]) for a, _ in REPORT] for r in rep])

# 2. Race forecasts, one election ahead
RACE = [
    ("model", "model"), ("chamber", "chamber"), ("Year", "year"), ("state", "state"),
    ("race", "race"), ("dno", "district_number"), ("special", "special"),
    ("democrat", "democratic_candidate"), ("republican", "republican_candidate"),
    ("unopposed", "unopposed"), ("inc", "incumbent_party"),
    ("observed_vote", "dem_share"), ("vote_predict", "forecast_dem_share"),
    ("vote_sd", "forecast_sd"), ("win_pct", "dem_win_probability"),
] + [(f"{s}bound_{k}", f"{'lower' if s == 'l' else 'upper'}_{n}")
     for k, n in [("99999", "99_999"), ("9999", "99_99"), ("99", "99"), ("95", "95"),
                  ("90", "90"), ("80", "80"), ("75", "75"), ("66", "66"), ("50", "50"), ("10", "10")]
     for s in ("l", "u")] + [
    ("prob_comp", "close_race_probability"), ("lose.prob", "incumbent_party_loss_probability"),
    ("pres_vote", "pres_vote"), ("lagged_pres_vote", "previous_pres_vote"),
    ("lagged_gov_vote", "previous_gov_vote"), ("lagged_sen_vote", "previous_sen_vote"),
    ("lagged_house_vote", "previous_house_vote"), ("caucus_rule", "caucus_rule"),
]
races = decode("district_reports_one_election_ahead.csv")
rows = []
for i, r in enumerate(races, 1):
    rows.append([str(i)] + [num(r[a]) for a, _ in RACE])
write("race-forecasts.csv", ["forecast_id"] + [b for _, b in RACE], rows)

# 3. Candidate effects
CAND = [("id", "candidate_id"), ("name", "name"), ("state", "state"), ("party", "party"),
        ("chamber", "chamber"), ("last_race", "last_race"), ("years_in_office", "years_in_congress"),
        ("effect", "effect"), ("effect_lo", "effect_lower_90"), ("effect_hi", "effect_upper_90")]
cand = decode("candidate_effects.csv")
write("candidate-effects.csv", [b for _, b in CAND], [[num(r[a]) for a, _ in CAND] for r in cand])

# 4. Wrong calls by year (derived): the favourite is the candidate with a win
# probability above one half; the call is wrong when the other candidate won.
agg = defaultdict(lambda: [0, 0, 0, 0])
for r in races:
    k = (r["chamber"], int(r["Year"]), r["model"])
    a = agg[k]
    wrong = (float(r["win_pct"]) > 0.5) != (float(r["observed_vote"]) > 0.5)
    a[0] += 1; a[1] += wrong
    if r["unopposed"] == "0":
        a[2] += 1; a[3] += wrong
out = []
for (ch, y, m), (n, w, nc, wc) in sorted(agg.items()):
    out.append([ch, y, m, n, w, nc, wc, f"{wc / nc:.4f}"])
write("wrong-calls-by-year.csv",
      ["chamber", "year", "model", "races", "wrong_calls", "contested_races",
       "contested_wrong_calls", "contested_wrong_share"], out)
