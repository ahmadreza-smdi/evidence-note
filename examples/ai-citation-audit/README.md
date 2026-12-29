# Which firms lead in AI adoption? Check the claim behind a citation

[Ahmadreza Samadi](https://a-samadi.com/about.html) · 29 December 2026 · [فارسی](README.fa.md) · [العربية](README.ar.md) · [Español](README.es.md)

**A link to the right table can still leave the headline unclear.** In Spain, three different groups led on three measures in 2026. Large firms had the highest share using AI. Medium-sized firms gained the most percentage points. Small firms grew fastest relative to their starting share.

[Download the offline exercise](https://github.com/ahmadreza-smdi/evidence-note/releases/download/citation-audit-v1.0.0/Samadi-AI-Citation-Audit.html) · [All 50 comparisons](audit.csv) · [Source rates](observations.csv) · [Code and files](https://github.com/ahmadreza-smdi/evidence-note/releases/download/citation-audit-v1.0.0/Samadi-AI-Citation-Audit-1.0.zip)

## Check a sentence in a business report

Suppose an AI assistant writes “Small firms led AI adoption in Spain in 2026” and links to [Eurostat](https://ec.europa.eu/eurostat/databrowser/view/isoc_e_aits/default/table?lang=en). Before approving it, ask which calculation would justify the word *led*.

| Firms in Spain | Using AI in 2025 | Using AI in 2026 | Change in percentage points | Growth relative to 2025 |
|---|---:|---:|---:|---:|
| Small (10–49 people) | 17.2% | 28.6% | 11.4 | **66.3%** |
| Medium (50–249) | 30.1% | 48.9% | **18.8** | 62.5% |
| Large (250+) | 57.5% | **74.4%** | 16.9 | 29.4% |

The small-firm share rose by 28.6 − 17.2 = 11.4 percentage points. Dividing 11.4 by 17.2 gives about 66.3%. A reader who interprets 66.3% as the share using AI would more than double the reported rate.

A precise headline is **“Spain’s small firms saw the fastest relative growth in reported AI use from 2025 to 2026.”** The survey covers selected industries. It cannot say which product to buy or what return to expect.

## Try a citation audit

1. Save the single HTML file and open it locally. Choose Spain and 2025–2026. English, Persian and Arabic are available.
2. Select the highest final share, then small firms. Compare the result with the one you get by choosing relative growth. The source and six input rates stay the same.
3. Save the check as JSON. Open it in [Evidence Note](https://github.com/ahmadreza-smdi/evidence-note#use-it) using **Open saved JSON**. Review the sentence, source, scope, units and missing evidence before using the conclusion. Save any open work first.
4. Try Estonia in 2024–2025. Two of its leads are sensitive to the precision of the published figures.

This exercise matches a selected size group against a calculation. It cannot read an arbitrary answer, decide what the writer intended or verify a URL. The example sentence was written for the exercise. No model was benchmarked. The rates are real. The note records the date of the dataset update in the publication field. The source identifies survey years without an exact observation day, so the editor flags that field as missing.

## How often did the choice matter?

We compared three sizes in the same 25 EU countries in both periods. Each country counts once.

| Question | 2024–2025 | 2025–2026 |
|---|---:|---:|
| Did the two growth measures give different leaders? | 21 of 25 | 21 of 25 |
| Did the three measures give three different leaders? | 3 of 25 | 11 of 25 |
| Could the rounding check affect a leader? | 4 of 25 | 0 of 25 |

The 11 countries in 2025–2026 were Austria, Cyprus, Czechia, Estonia, Finland, Greece, Italy, Luxembourg, Slovenia, Spain and Sweden. In Belgium, small firms led both growth measures. The distinction does not always change the answer.

[Methods, exclusions and rounding checks](METHOD.md) · [Earlier comparison of percentage-point gains](https://a-samadi.com/tools/ai-use-by-firm-size/) · [Citation for this exercise](CITATION.cff)

Data © European Union, Eurostat, [isoc_e_aits](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/isoc_e_aits?format=JSON&lang=EN), updated 15 December 2026 and retrieved 29 December 2026. Ahmadreza Samadi calculated the comparisons. Exploratory, AI-assisted work without independent review or Eurostat endorsement.
