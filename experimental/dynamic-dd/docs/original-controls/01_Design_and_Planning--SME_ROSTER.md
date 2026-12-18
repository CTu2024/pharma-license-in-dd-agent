> Current workflow: [Start here](../START_HERE.md). The coordinator also uses an independent quantitative reviewer and two-pass verification. The original inventory and test procedures below are historical context.

# SME roster and classification

Decision test (from the article): a **subagent** only if (a) the work digests a large document set that would bloat the main context, or (b) it runs in parallel with a context that can be discarded, or (c) it needs independence. Otherwise a **skill** inside the main loop, so findings stay in one shared context.

| # | SME | Type | Why |
|---|---|---|---|
| 1 | Scientific / mechanism of action | Skill | Judgment on a short evidence summary; needs to be seen by clinical, safety, competitive |
| 2 | Regulatory | Skill | Judgment, needs clinical + CMC findings in the same context (already written) |
| 3 | Safety / pharmacovigilance | Skill | Interprets the clinical subagent's safety extract; tightly coupled to clinical and regulatory |
| 4 | Competitive landscape | Skill | Moderate research via tools; feeds commercial and valuation |
| 5 | Commercial / market | Skill | Builds on competitive, pricing; needs shared context |
| 6 | Pricing and reimbursement | Skill | Same chain as commercial |
| 7 | Finance / valuation | Skill | Consumes everyone's outputs; must sit in the main context |
| 8 | Deal terms / legal | Skill | Needs regulatory, IP, valuation in context; contract review is bounded |
| 9 | Licensor / partner assessment | Skill | Short research; cross-checks other experts |
| 10 | Supply chain / manufacturing capacity | Skill | Follows CMC output |
| 11 | Compliance / ethics / ABAC | Skill | Checklist plus screening tools |
| 12 | Clinical data package | **Subagent** | CSRs, SAPs, tables are huge; returns a compact structured extract |
| 13 | Preclinical / toxicology | **Subagent** | Many long study reports; same pattern |
| 14 | CMC / quality | **Subagent** | Large dossier and batch records |
| 15 | IP / freedom to operate | **Subagent** | Patent landscape is large and parallelizable per patent family |
| 16 | Independent verifier | **Subagent** | Needs independence (already written: VERIFIER_SUBAGENT_PROMPT.md) |

Revisit after your first eval run: move a skill to a subagent only if the eval shows context bloat or conflicting instructions; fold a subagent into a skill if the compact extracts lose information the other experts need.

Files:
- skills/<name>/SKILL.md (11 skills)
- subagents/<name>.md (4 subagents + shared brief template) and 03_Expert_Subagents/verifier.md
- 04_Shared_Rules/OUTPUT_FORMAT.md (return format all agents use)

Stage and modality:
- 05_Stage_Modality_Therapeutic_Area/STAGE_GATE.md runs first; stage_expectations.md, three modality files and the chronic disease overlay define what to expect. All are drafts requiring SME validation.
