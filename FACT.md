# Fact check

Reviewer: Codex gpt-6.1-sol (reasoning high), 18 December 2026, independent of the wrangler, on commit of 18 Dec (pre-publish).

Checked: row and column counts against the decoded source (all match); 32 spot values across the four files (all match; every retained column mapping passed an exhaustive comparison); every number in "What stands out", the description and the chart labels recomputed from the CSVs (all correct: 45.4 vs 20.0 House misses per election in the 1960s vs 2020-2024; 1966 60/381; 2004 and 2016 11; 2024 12/407; nine elections over 50 since 1950; 95.8% inside the 95% interval; 1 of 14,478 outside 99.99%; Senate 47/163 in the 1970s and 11/103 in 2020-2024; Gene Taylor 8.67).

Verdict: PASS WITH FIXES. Fixed: scope wording (2020-2024, since 1950), coverage ("races the model covers", preliminary pre-1946 extension, source exclusions), field descriptions (model year ranges, missing names, open seats, unopposed scoring), "in a close race" qualifier, licence wording (upstream terms unspecified; CC BY 4.0 covers DataHub's compilation).
