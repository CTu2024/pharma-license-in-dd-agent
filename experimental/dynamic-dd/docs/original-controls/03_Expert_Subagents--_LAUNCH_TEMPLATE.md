# How the coordinator launches a subagent

Subagents start with no memory. Each launch must be self-contained. Fill this in and send it with the subagent's brief file.

```
SUBAGENT: [quantitative | clinical-data | preclinical-tox | cmc-quality | ip-fto | verifier]
DEAL: [asset, indication, licensor, territories]
STAGE AND MODALITY: [confirmed stage | modality | chronic disease overlay Y/N]
EXPECTATIONS: [paste the relevant lines from findings/stage-checklist.md: what is EXPECTED, NOT EXPECTED, FORWARD-LOOKING]
CONTROLS: include DECISION.md, scope ID, cutoff, applicable stage overrides and register requirements.
TASK: [one specific question, e.g. "Extract efficacy and safety from the Phase 2 CSR and flag protocol deviations"]
DOCUMENTS: [EXACT full file paths (document IDs alone are not enough; run 1 of case A had two subagents unable to find files by ID). List every file the agent may read; nothing else]
CONTEXT FROM OTHER EXPERTS (only what is needed, max 10 lines): [ ]
RETURN: standard format in 04_Shared_Rules/OUTPUT_FORMAT.md plus the structured extract defined in your brief
LIMITS: max [N] turns, max [N] words in return, read-only, no outside contact
COORDINATOR SAVES READ-ONLY REVIEWER OUTPUT TO: findings/raw/<subagent>-<date>.md (full extract); return only the compact version to the coordinator
```

## Coordinator handling of results
1. Read the compact return. Spot-check at least 3 key facts against the cited source before relying on them.
2. Save the full extract to the findings folder; do not paste it into the main context.
3. If the extract is missing something another expert needs, send a narrow follow-up task to a new subagent instead of loading the documents yourself.
4. Record which claims were verified in `findings/log.md`.

## Parallelism rules
- Subagents are read-only, so they can run in parallel (for example one IP subagent per patent family, one clinical subagent per study).
- Each parallel subagent returns the same structured schema so results can be merged.
- Never let two subagents write to the same file.
