# Plan (coordinator writes on turn 1, revises as results arrive)

Claimed stage: [ ]   Confirmed stage (from evidence): [ ]   Modality: [ ]   Chronic disease overlay: [Y/N]
Stage discrepancy noted: [ ]
Deal: [asset | indication | licensor | territories | deal type]
Date started: [ ]   Human owner: [ ]   Budget: [turns / cost]

## Scope decisions
| Expert | Type | Needed? | Why / why skipped | Phase | Status |
|---|---|---|---|---|---|
| clinical-data | subagent | | | 1 | not started |
| preclinical-tox | subagent | | | 1 | |
| scientific-moa | skill | | | 1 | |
| regulatory | skill | | | 1 | |
| ip-fto | subagent | | | 1 | |
| commercial-market | skill | | | 1 | |
| safety-pharmacovigilance | skill | | | 2 | |
| cmc-quality | subagent | | | 2 | |
| competitive-landscape | skill | | | 2 | |
| pricing-reimbursement | skill | | | 2 | |
| supply-chain-manufacturing | skill | | | 2 | |
| licensor-assessment | skill | | | 2 | |
| compliance-ethics | skill | | | 2 | |
| deal-terms-legal | skill | | | 2 | |
| finance-valuation | skill | | | 3 | |
| verifier | subagent | | | 3 | |

## Dependencies (do not run an expert before its inputs exist)
clinical-data, preclinical-tox -> safety, scientific, regulatory
cmc-quality -> supply-chain
ip-fto -> finance, deal-terms
competitive, pricing -> commercial -> finance
all experts -> finance -> verifier -> memo

## Plan changes
(date | what changed | why)
