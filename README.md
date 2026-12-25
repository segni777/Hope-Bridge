# HopeBridge | Can the shelter stay within budget?

**Independent portfolio case • synthetic financial records • September 2025**

[Board brief](Board-brief.pdf) · [Interactive Excel model](HopeBridge.xlsx) · [SQL](close.sql)

A nonprofit treasurer needs two decisions before the next payroll cycle. How much funding should the shelter seek, and how much temporary liquidity would protect services while reimbursement claims clear?

## Recommendation

At the Q3 run rate, shelter will spend $1,255,374 against $1.2 million. Other programs offset $35,393 of that overrun in the consolidated report. Each award has its own spending restrictions. The $19,981 consolidated gap understates the shelter decision.

| Award | Cost driver | YTD variance | Year-end variance |
|---|---|---:|---:|
| S1 | Staffing | −$20,307 | −$31,631 |
| S2 | Lodging including outreach | −$15,899 | −$23,743 |
| F1 | Supplies | $12,074 | $14,584 |
| F2 | Transport including outreach | $5,053 | $6,800 |
| W1 | Coaching | $6,922 | $8,732 |
| W2 | Training including outreach | $4,563 | $5,277 |

Variance equals budget less expense. S2 includes $1,800 of outreach through September. Before recommending staffing reductions, request hours, overtime rates and occupied bed-nights. The ledger alone cannot distinguish higher prices from increased demand.

## Reproduce the close

Run `python3 run.py` in the extracted folder with Python 3.10 or newer. No third-party dependencies are required. The script loads three CSVs into SQLite, executes close.sql, checks totals and writes monthly.csv, bridge.csv and close.json. These outputs are included. The PDF and Excel inputs are September snapshots.

| Source | Grain and definitions |
|---|---|
| data/ledger.csv | One posting per id. Amount is positive expense in whole USD. Eligible is 1 for claimable costs and 0 for unrestricted outreach. Three identical repeated rows test deduplication. Conflicting IDs stop the close. |
| data/budget.csv | One program and award per calendar month, period 1–12. Annual plan per award equals the assumed reimbursement cap. |
| data/claims.csv | One claim per award and service month. Submitted and received are cumulative dollars at close. September is unfiled. |
| monthly.csv | Award then period, 72 rows. Expense and eligible cost are blank in open months. Zero filed and paid indicate no activity. |
| bridge.csv | Six award balances. Q3 is July–September cost. |

Aggregate postings before joining to claims to avoid counting one claim per posting. The control equation is **$1,882,591 expense = $5,400 excluded + $213,427 eligible unfiled + $211,222 filed unpaid + $1,452,542 received**. Collecting claims affects cash only. With flat excluded costs, full-year shelter costs include $2,400 of outreach. The remaining $52,974 of excess eligible cost exceeds the two shelter caps combined.

## Test the model

Open Board in Excel. Change blue inputs one test at a time, then undo. Amounts display rounded dollars.

| Test | Change | Expected result |
|---|---|---|
| Base | Leave defaults | Cash low $23,880 on Oct 28. Reserve gap $76,120. |
| Collections delayed | Liquidity B21 = 2 | Cash low −$74,180 on Nov 11. Reserve gap $174,180. |
| Shelter demand rises | Awards L6 and L7 = 5% | Shelter overrun rises to $71,332. |
| Partial savings | Awards L6 and L7 = −5% | Shelter still exceeds plan by $39,416. |

Awards uses the last closed quarter as the next quarter baseline. Each percentage changes total award spending. Liquidity spreads Q4 cost evenly over 13 weeks through Dec 30 and assumes no Dec 31 payment. Opening unrestricted cash is $220,000. The $100,000 reserve is a management assumption. August, September and projected October claims clear in weeks 5, 9 and 13. October equals one third of projected Q4 cost less $600 outreach. Assume sufficient cap for October, full acceptance and no other flows. Enter only nonnegative whole weeks of delay. Receipts beyond the horizon drop out. The proposed credit line is uncommitted and excluded from cash balances.

## Next monthly close

This model covers a fixed September close. For corrections rerun the script and paste monthly.csv values into Monthly A4:H75 in the supplied order. Verify every Awards check is zero and compare costs and claims with bridge.csv. For October, extend the SQL cutoff to 10 and trailing period to 8–10. Extend each Excel YTD range by one month, move the trailing range forward and forecast two months at the trailing monthly average. Refresh the chart, bank balance, claim timing and weekly payment dates. Review award caps before projecting additional collections. Reissue the brief after review.
