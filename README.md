How often does a forecast pick the wrong winner of a US House race? This dataset gives the forecast and the result for the House races of 1868 to 2024 and Senate races from 1918 that the authors' model covers, made by a model that saw only earlier elections and no polls, with yearly accuracy scores and estimates of how much each candidate helped or hurt their party. It comes from ElectIt, by Danny Ebanks, Jonathan N. Katz and Gary King.

## What stands out

- **House races have got easier to call.** The forecast picked the wrong winner in about 45 contested House races an election in the 1960s and about 20 in 2020-2024. Since 1950 its worst year was 1966 (60 of 381); its best were 2004 and 2016 (11 each). In 2024 it missed 12 of 407.
- **The misses cluster in wave years.** Since 1950 nine elections brought more than 50 wrong calls, among them 1966, 1974, 1994 and 2010, when a national swing moved many seats the same way at once.
- **The stated uncertainty is about right.** On average 96% of contested House results fell inside the forecast's 95% interval. Of about 14,500 contested House races since 1950, one fell outside the 99.99% interval.
- **Senate races are harder.** Nearly three contested Senate races in ten were called wrong in the 1970s, one in nine in 2020-2024.
- **A few candidates are worth several points.** The largest estimated candidate effect is Gene Taylor's (Democrat, Mississippi): almost 9 points of the two-party vote in a close race above what his district's lean and incumbency predict.

## Data

- `data/wrong-calls-by-year.csv`: races the forecast called wrong, by chamber, year and model, 128 rows. Derived here from the race forecasts: a call is wrong when the candidate given more than an even chance lost.
- `data/forecast-accuracy-by-year.csv`: the authors' yearly accuracy reports, 538 rows: error, bias, how many results fell outside each predictive interval, and expected against actual defeats of incumbents. Both honest forecasts (one election ahead) and in-sample fits, over all races and over contested ones.
- `data/race-forecasts.csv`: one row per race, 33,805 rows: candidates, incumbent's party, the result, the forecast's mean and spread, the chance the Democrat wins, intervals from 10% to 99.999%, and the earlier results the model used.
- `data/candidate-effects.csv`: 15,973 House and Senate candidates of 1946 to 2024, each with an estimated effect on their party's vote and its 90% interval.

Vote shares are the Democratic share of the two-party vote, from 0 to 1.

## Method

The forecasts come from the authors' LogisTiCC model (an additive logistic t model with contemporaneous correlations), which predicts each race's Democratic two-party vote from its past results (its own lagged vote and the district's lagged presidential, Senate and governor votes), incumbency, open seats, the South, uncontested races, a midterm penalty, candidate effects and a national swing it does not know in advance. "One election ahead" means each year is forecast by the model fit only on the years before it.

Three models cover different eras: `production` for the House from 1950 and the Senate from 1960, `pre-1946 set A` for the House 1868 to 1916, and `pre-1946 set B` for the House and Senate 1918 to 1948. Senate forecasts for 1950 to 1958 are not in the one-election-ahead file. Results before 1946 come from the authors' extension of the model back to the 1860s, which they call preliminary. The source leaves out some races its model cannot score (for example at-large seats and races missing an earlier presidential vote), so not every election of every year is here. An unopposed race has no vote share; the model scores it as 75% for the party that ran, and the wrong-call counts treat it as called right. The authors' in-sample race file (36,543 rows) is not copied here; their yearly reports for it are in `forecast-accuracy-by-year.csv`.

Changes made here: the files were decoded from the format the ElectIt page serves (base85-encoded gzip inside JSON), columns were renamed to readable names, the empty `crps` column and two undocumented columns (`pres_party`, `pres_party_coattails`) were dropped, a row number was added to the race forecasts (some districts held two special elections in one year), and the wrong-calls table was computed. `mean_incumbent_party_loss_probability` and `mean_close_race_probability` are the source's `E.lose.prob` and `E.comp.prob`, which its page does not describe; the names are read from the matching race columns.

Sources of the returns behind the model, as the authors list them: from 1950, the panel of the paper's replication package (Jacobson's House files, ICPSR 00002 and 6311, the MIT Election Lab and Voteview, with the Clerk's Statistics of the Congressional Election or a state's certified canvass deciding conflicts); before 1950, ICPSR 00002, Voteview and Wikipedia's election pages.

## Source and licence

Danny Ebanks, Jonathan N. Katz and Gary King, [ElectIt](https://gking.harvard.edu/electit/), report files `election_reports`, `district_reports_one_election_ahead` and `candidate_effects`, retrieved 18 December 2026 and archived in `archive/`. Paper: Ebanks, Katz and King (2026), "If a Statistical Model Predicts That Common Events Should Occur Only Once in 10,000 Elections, Maybe It's the Wrong Model" (under review).

The authors write: "We make these forecasts (including all data, methods, and procedures) public because academics learn by making themselves vulnerable to being proven wrong." The page states no licence. Upstream terms are therefore unspecified. Election results are facts; DataHub applies CC BY 4.0 to its compilation and changes, and asks that you credit the authors as above. The authors have not reviewed or endorsed this copy. Their 2026 forecasts and the poll feeds shown on the page (RealClearPolitics, Silver Bulletin, FiveThirtyEight) are not included.

## Upkeep

Frozen snapshot of 18 December 2026. `scripts/fetch.sh` downloads the source files and `scripts/build.py` rebuilds every CSV from them.
