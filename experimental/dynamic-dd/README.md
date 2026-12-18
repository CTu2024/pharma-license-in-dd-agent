# Pharmaceutical dynamic DD — experimental pilot

**New experimental model portability:** [connect Claude, Gemini or compatible hosted/local models](MODEL_PORTABILITY.md). Existing Codex workflow is preserved. Offline tests only; live endpoints are unvalidated.
The same risk-based controller as Japan MedTech, with independent domain skills and stage × modality × indication × territory controls. There are 25 skills: three core, two assurance/challenge, sixteen specialist workstreams and four modality/therapeutic overlays. The original 11 expert skills and six independent/subagent briefs are preserved verbatim; original stage rules and shared decision controls are retained. No private case data, answer key, prior memo or confidential data inside this version. Existing Pharma team stays intact.
Read AGENTS.md, docs/shared-controls.md and docs/dynamic-routing.md. Scope public screen vs authorized full review; deliver exact source packet and question; do not run blindly from a data room. Dry run first with `python3 runner.py --packet /private/packet.md --assignment /private/question.md --out /private/dry-run`. Actual calls require explicit `--execute` AFTER runtime/usage smoke verification. Optional `--skills` routes selected specialty skills including modality overlaps; stage gate with original expectations always loaded for lead. Check decision-driving claims independently; quantitative work may require separate scoped agent. Legacy instructions inside preserved refs do not dictate fixed roles, global installation or bypass scope.
Run `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v`. This validates controller behavior in fixtures, not real clinical, legal or financial expertise. Separate case data and approval are required for a fresh blinded Pharma DD test. No production migration.

Live execution also requires a human-confirmed scope file: copy templates/scope.example.json, fill each product/version × indication × territory, cutoff, decision, modality/claimed stage and actual source permission; confirm it only after human review. Pass `--scope /private/scope.json` to the controller. Unknown stage is allowed but is not proof of phase. Optional source_windows in scope map exact packet locator labels to vetted Python character offsets [start, end); with a complete index for a specialist request, only those excerpts plus scope are provided. If incomplete, the full authorized packet is provided and the routing log records that fact. Do not supply a misleading excerpt or unauthorized data. The case owner must validate cutoff and permissions; the controller cannot authenticate these.

## Volunteer testing

Start with the [live validation guide](LIVE_VALIDATION.md) and return the [feedback form](VALIDATION_FEEDBACK.md) privately to the repository owner.

## Release status

Experimental supervised pilot, not production-ready. Offline controller tests only; live dynamic dispatch, telemetry and real-asset quality remain unvalidated. Actual subscription credit savings are not established. Model access varies by runtime and the listed rate card is a dated estimate, not a universal price. All real source packets, outputs and usage logs must stay outside the repository. Existing workflows remain available.

## Relationship to the repository's two operational modes

The parent repository's Scouting and Primary Diligence workflows remain separate, intact fallbacks. This pilot is an optional bounded analytical component for a human-authorized diligence engagement. It must not automatically transition from Scouting, execute a CDA, change confidentiality permissions, contact a counterparty, or authorize a transaction. A public/non-confidential screen is not a full Primary Diligence engagement. Map REVIEW_REQUIRED/HOLD and the findings to the appropriate parent workflow and retain human decision authority. Review the parent repository's disclaimer and permission boundaries.
