# Solar Pro 4 handoff: pre-report package

## Final project decision

Primary AO: **AO 613 — Epileptic seizure (뇌전증 발작)**.

AO 896 is a comparison endpoint only. AO 341 and AO 352 are documented secondary candidates; AO 352 has an AOP-Wiki AO/KE classification ambiguity.

## Report-ready evidence

1. DB roles and limitations: `db_use_decision.md`
2. AO selection rationale: `ao_comparison_rationale.md`, `ao_decision_log.md`
3. AOP nodes and pathways: `aop_network_evidence.csv`, `aop_network_step2.md`
4. Identifier join rules: `db_connection_schema.md`
5. Row-level evidence format: `connection_evidence_template.csv`
6. Current queried records and failures: `connection_evidence.csv`, `db_connection_status.md`
7. Visuals: `ao_selection_visualization.svg`, `aop_network_visualization.svg`, `db_connection_map_v2.svg`, `final_project_map.svg`

## Interpretation rule

Do not report a candidate combination or interaction type until two substances share a verified gene/target/pathway node and the source provides direction/action and relevant assay or phenotype context. Database overlap alone supports prioritization only; it does not prove synergy, additivity, antagonism, or clinical risk.

## Blocking item before Solar Pro 4

CTD row-level extraction remains required for a fully evidence-backed combination analysis. ChEMBL is auxiliary and may remain a documented failed/partial source. The report should be generated only after the CTD extraction rows are added or the report explicitly labels the analysis as an incomplete connectivity pilot.
