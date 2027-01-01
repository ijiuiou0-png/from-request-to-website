# What happens if you leave out the biggest job board?

I would have picked photo work on volume alone. In our December 30, 2026 snapshot it had 95 listings and app migration had 57. Here’s what happens to that gap as the comparison changes.

| Which listings count? | Product images and photos | App migration |
|---|---:|---:|
| All listing URLs | 95 | 57 |
| Whole-project budgets in USD | 26 | 22 |
| The same budgets, excluding Freelancer | 8 | 8 |
| Of those eight, listings with an award, hire or contract marker | 4 | 5 |

The two eights describe this sample. A buyer may have posted the same job twice. One board might display hiring history that another omits. Neither a listed budget nor an award confirms a payment.

## Reproduce it offline

Run these commands from the repository root with Python 3.9 or newer. No account, package installation or network connection is needed.

~~~sh
python3 workshop/source-check/mix.py
python3 -m unittest discover -s workshop/source-check
~~~

The input is an [eight-row CSV](dec30.csv) with the English labels and counts from the [published category totals](https://lobsterdiary.com/buyer-requests/validate-saas-ideas-from-freelance-jobs/signals.csv). The 513 individual briefs are excluded. This exercise checks the arithmetic of an aggregate. It cannot reclassify the underlying posts.

## The two filters overlap

Of the 127 listings with whole-project USD budgets, 39 had a marker and 40 came from other platforms. Start each count from the same 127. Their intersection is 19.

| Source | Marker | No marker recorded | Total |
|---|---:|---:|---:|
| Freelancer | 20 | 67 | 87 |
| Other platforms | 19 | 21 | 40 |
| Total | 39 | 88 | 127 |

Try it on a shortlist. Give each listing one category. Take out the platform that supplies the most observations. Check which categories disappear, then read a near miss. For example, all six phone support budgets disappear here. I'd look for phone support on another board before dropping the idea.

To use another snapshot with the same definitions, copy the CSV outside the repo, keep the headers and supply its path as the first argument. To work from your own excerpts and omit a source by name, see [the original exercise](../GUIDE.md).
