# How to reproduce the citation audit

**Ahmadreza Samadi · 29 December 2026** · [Results and exercise](README.md) · [Version 1.0.0](https://github.com/ahmadreza-smdi/evidence-note/releases/tag/citation-audit-v1.0.0)

## From a citation to a checkable statement

For a sentence such as “small firms led”, record the country, period, firm sizes, measure and source. Test one interpretation at a time. This exercise asks whether one chosen size leads on published estimates. The answer says nothing about statistical significance or the overall reliability of an assistant.

For each country, compare three enterprise sizes. Use the same start year, end year and measure for all three.

* **Share** is the final rate of enterprises reporting use of at least one of the surveyed AI technologies.
* **Points** is the end percentage minus the starting percentage.
* **Relative** is 100 times the point change divided by the starting percentage. The calculation requires a positive starting rate.

The program ranks exact fractions of the published values before rounding relative changes to one decimal place. A tie in the input comparison stops the program for review. The highest percentage need not belong to the group with the largest headcount or the most firms.

## Data

Data © European Union, Eurostat. The [live dataset](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_e_aits?format=JSON&lang=EN) is isoc_e_aits. The source edition was updated on 15 December 2026. The [survey metadata](https://ec.europa.eu/eurostat/cache/metadata/en/isoc_e_esms.htm) describe coverage and measurement. The [archived extract](https://github.com/ahmadreza-smdi/ai-adoption-gap/blob/firm-size-v1.0.0/size/observations.csv) was retrieved on 29 December 2026. Its source TSV and extraction code are in the [earlier package](https://github.com/ahmadreza-smdi/ai-adoption-gap/tree/firm-size-v1.0.0/size). We checked the rates and flags against the live JSON on that day. A later source revision may change the result.

The series uses annual frequency A, selected industries C10-T951_X_L, AI technology ANY and unit PC_ENT. Size counts employees and self-employed people in the enterprise as a whole. We use 10–49, 50–249 and 250 or more. The exercise excludes enterprises below ten people. It compares reported rates across survey years and cannot track individual firms, quantify profitability or establish cause.

We used the same panel as the [earlier size study](https://a-samadi.com/tools/ai-use-by-firm-size/). A series break for small firms in the Netherlands in 2025 and a missing medium-firm rate in Portugal in 2026 exclude those two countries from both periods. The EU aggregate and overlapping combined size classes are excluded. We retained the original rows in observations.csv for checking. The new comparison was exploratory, with the Spain illustration chosen after seeing the results.

## Rounding and uncertainty

Allow each of the six published rates to move independently by up to 0.05 percentage points in either direction. This is a conservative sensitivity check at half of the 0.1-point display step. Both growth measures increase with the final rate and decrease with the starting rate here. To test a leader, compare its lowest possible value against every rival's highest. Flag equality as well as a reversal. This is a precision check, not a confidence interval. Survey error could be larger.

In 2024–2025 the relative result is sensitive in Bulgaria and Estonia. Point gains are sensitive in Estonia, Finland and Malta. In Finland the conservative bounds just meet. For 2025–2026 all 75 leads were unchanged under this check.

## Run locally

Use Python 3.10 or later inside the extracted exercise directory. No dependency installation or network connection is needed.

```sh
python3 -B audit.py
python3 -B audit.py --csv > reproduced.csv
python3 -B build.py --check
python3 -B -m unittest -v test_audit
```

The first command checks the input digest, coverage, flags and output bytes. The second emits the 50 comparisons. The third rebuilds the portable HTML in memory. Running build.py without arguments rewrites that HTML. The tests include a separate enumeration of the 64 boundary cases in each row.

In audit.csv, start_pct and end_pct are percentages of firms. gain_pp is the percentage-point change. relative_pct is the relative percentage increase. The share, points and relative fields identify the leading size. three_distinct and growth_disagrees are 1 when true. sensitive_to_rounding lists affected measures and stays empty when none is flagged.

The JSON note is a record of the chosen interpretation. Its source is real, so the fictional-source flag is false. An unsupported choice is marked as contradicted by the published point estimates. Check any rounding warning before reporting it. The tool records the source snapshot access date, even if you open it later. No personal data, lookup service or model is required.
