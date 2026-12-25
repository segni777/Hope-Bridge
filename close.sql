-- Same export ID must denote the same posting. Conflicts fail in run.py.
CREATE VIEW postings AS SELECT DISTINCT * FROM ledger;
CREATE VIEW monthly AS
WITH expenses AS (
 SELECT award,period,sum(amount) actual,sum(amount*eligible) eligible_cost
 FROM postings GROUP BY award,period
)
SELECT b.*, e.actual,e.eligible_cost,coalesce(c.submitted,0) filed,
 coalesce(c.received,0) paid
FROM budget b LEFT JOIN expenses e USING(award,period)
LEFT JOIN claims c USING(award,period);
CREATE VIEW bridge AS
SELECT program,award, sum(plan) annual_plan,
 sum(case when period<=9 then plan else 0 end) ytd_plan,
 sum(actual) spent,sum(actual-eligible_cost) excluded,
 sum(eligible_cost-filed) unfiled,sum(filed-paid) pending,sum(paid) collected,
 sum(case when period between 7 and 9 then actual else 0 end) q3
FROM monthly GROUP BY program,award;
