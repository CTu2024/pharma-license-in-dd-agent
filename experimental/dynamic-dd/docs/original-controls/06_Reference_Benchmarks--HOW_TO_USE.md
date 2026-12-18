# Benchmark table: how to fill and use

File: benchmarks_TEMPLATE.xlsx (all values blank on purpose). Copy to `benchmarks.xlsx` when populated and record the version in the Version sheet.

## Who fills it
Finance/valuation DRI, with the clinical and regulatory DRIs reviewing PoS rows and modifiers. Business development fills Comparable_Deals and Royalty_Upfront. Commercial fills Launch_Analogues.

## Order of work
1. PoS_by_Stage: pick one primary source, fill Low/Base/High per modality and transition, with N, period and notes. Prefer chronic-disease rows; if only all-area data exist, enter them and mark scope "All".
2. Check Cumulative_PoS (calculated). Blank transitions are flagged because the product would understate risk.
3. PoS_Modifiers: define each modifier, its range, and the evidence required to apply it. Set a cap rule.
4. Cost_Time: internal actuals first, public data second.
5. Discount_Rates, Comparable_Deals, Launch_Analogues, Royalty_Upfront.
6. Version sheet: owner, date, reviewer.

## How the finance-valuation skill uses it
- Looks up the PoS row for the asset's confirmed stage and modality; uses Base for the base case and Low/High for scenarios.
- Applies modifiers only when the stated evidence exists, logs each one (modifier, evidence, effect), and respects the cap.
- Takes cost and duration by stage from Cost_Time, rates from Discount_Rates.
- Sanity-checks deal value against Comparable_Deals and Royalty_Upfront for the same stage.
- If a needed cell is blank, it reports "benchmark missing" and shows the result as a labelled assumption range; it does not invent a value.

## Quality rules
- Never mix definitions across rows. Do not combine a source's phase-to-phase rates with another source's likelihood-of-approval figure.
- Small N rows get a "low confidence" note and wider Low/High.
- Refresh annually. Record changes.
- A human SME signs off before real deals use the table.
