# eBay Resale Product Analyzer

Ishfaq Shah and Carlos Gallego

The analysis flags offers priced at least 15% below the median delivered price of five or more comparable listings. Of 60 offers, 55 had sufficient matches and four qualified for review.

## View the results

Download and extract the repository ZIP. Open Dashboard.html in a browser. It starts with the review list. Choose All decisions to see every observation. See [Report.pdf](Report.pdf) for the evaluation and limitations.

## Reproduce the results

Run from the extracted folder using Python 3.9 or later

```sh
python3 analyze.py
python3 dashboard.py
```

On Windows use py instead of python3. No packages, keys or network access are needed. The first command rebuilds results.csv and prints the checks in the report. The second rebuilds Dashboard.html.

## Data and scoring

[listings.csv](listings.csv) contains 60 pre-owned US search observations collected through web search on December 14, 2026. All monetary values are USD. Local IDs refer to observations, not eBay item numbers. The search_url field records the source query. Search results change, so exact offers may not reappear. The code analyzes the saved snapshot and does not refresh eBay.

Offer means the seller allowed Best Offer submissions at the time of indexing. The price is the displayed ask. Free delivery is 0. Feedback is the displayed percentage, which can be 0 for a seller with no ratings. Package is a classification based on the listing title. Standard includes Switch Lite units without an advertised major bundle. Unclear means package contents could not be established.

In results.csv, price columns use asking price alone. Delivered columns include shipping. Flags equal 1 when the discount meets the indicated percentage. Blank scores mean insufficient peers. The action uses the delivered 15% rule. No transaction or resale profit is assumed.
