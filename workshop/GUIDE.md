# How to check a product idea against real requests

Start with one request. What would the buyer send back for a revision? Write that down in a private copy of **review.csv**. Borrow a phrase from that answer and try it in a second industry. An event planner who says two bookings “clash” may have more in common with a tutor coordinator than with another event planner.

## Run the three exercises

Extract the download and open **index.html** in a browser. It runs offline. Try changing the search phrase, adding half an hour to the photo edit and hiding the stage’s return time. Use only excerpts you have permission to process. Reloading clears the form.

If you prefer Python, use Python 3.9 or later. From the workshop folder, run the following commands. They use the standard library.

~~~sh
python3 check.py
python3 check.py examples.csv booking clash "200 tutors"
python3 check.py examples.csv booking clash "200 tutors" --exclude "Board B"
python3 -m unittest discover
~~~

## How the counts work

Our December 1–30, 2026 sample included 344 help requests and 354 project briefs. Six requests and 88 briefs only had summaries. That left 338 requests and 266 briefs with text or excerpts we could search.

| Search term | Matching rows | What to check |
|---|---:|---|
| booking | 13 | One match concerned an accounting entry. One row also contained clash. |
| clash | 2 | Stage hire and tutoring both appeared. |
| 200 tutors | 2 | One row also contained clash. The two project IDs may describe the same job. |

The sets overlap. Fifteen rows matched at least one term and 589 matched none. **counts.csv** holds five mutually exclusive combinations. Each 1 marks a match in one row, regardless of how often the phrase occurred. The historical table lets you check the sums. We chose these words after reading the cases, and the original texts are private.

The sample in **examples.csv** has seven fictional records. Six have text. Five match at least one term, spanning four supplied event labels. Excluding Board B leaves three matches. The [job board exercise](source-check/README.md) explores a separate sample of 513 listing URLs.

## Try your own cases

Copy **template.csv** to a private folder. Fill in a unique ID, the source, the kind of request, an optional event label and the text you can use. Leave text blank for summaries. When two posts likely refer to the same job, keep both IDs, give them the same event label and record your reason in **review.csv**. Keep uncertain cases unlabeled.

Search uses case-insensitive substrings. Each term counts once per matching row. The output includes the union, sources with hits and supplied event labels. It cannot identify unique buyers. Leave out one source and compare. If a category disappears, look for the same action on a different platform.

## Eight questions from our research table

The year-end snapshot had 12,194 rows. We could read details for 11,997 of them. Another 197 revenue rows counted only in aggregate. Each row belongs to one category.

| Evidence | Rows | Question to ask |
|---|---:|---|
| Checkout | 172 | When does the product ask for payment? |
| Revenue | 292 | Can you tie any revenue to the feature? |
| Traffic changes | 1,261 | Did both measurements use the same method? |
| Search intent | 6,642 | How would a customer describe the task? |
| User problems | 965 | Where did someone get stuck? |
| Feature gaps | 1,059 | What is missing after following the instructions? |
| Product updates | 1,240 | Can you still reproduce the problem? |
| Project briefs | 563 | What did the budget cover, and was anything paid? |

Start with a problem and a brief, then choose the next question based on what you still need to know. We used funding announcements to find tools to compare. The companies in those announcements did not enter the buyer count.

## A test that can change your mind

Take two anonymized past cases with known outcomes. One booking conflicted, the other just fit. Hide the answers. Could a shop tell them apart with only the information it had at quote time? If it cannot, identify the missing field. Even two correct calls leave a question open. Will the shop run the next check without you?

The MIT license in this folder covers the original workshop code, templates and teaching materials. Third-party material, production software and the field notes outside this folder are separate.
