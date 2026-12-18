# Solar Pro 4 report skill

## Objective

Write a concise English report (maximum 20 pages) from `data/` and `experiment/`. The report must be reproducible in its main conclusion from the repository files, even if exact prose or layout differs.

## Required conclusion discipline

- Treat AO 613 (Epileptic seizure) as the selected endpoint.
- Explain why AO 613 was selected and why AO 896 was retained only as a comparator.
- Separate verified database observations, computational prioritization, and experimentally demonstrated interaction.
- Do not claim synergy, additivity, antagonism, or clinical risk from database overlap alone.
- If a CTD/ChEMBL row is missing or query-failed, report it as missing/query-failed, never as “no association.”

## Required report content

1. Database-role table: database, question answered, extracted records.
2. Identifier connection map: INCB/PubChem → CTD/ChEMBL → gene/protein/pathway → AOP node. Solid lines are direct identifier joins; dashed lines are interpretive mappings.
3. Evidence table with one row per connection, source URL, retrieval date, match method, and uncertainty.
4. Candidate-combination section. Select a combination only if verified shared target/pathway evidence supports it; otherwise state that no defensible combination was selected.
5. Official or primary literature only for material outside the databases.
6. Compact figures and tables. Avoid repeating figure contents in prose.

## Figure set

Use the generated files in `experiment/figures/`: AOP node counts, AO evidence status, and pilot identity coverage. Also use the SVG maps in `experiment/` where appropriate.

## Style and length

Use 11 pt body text, short paragraphs, descriptive captions, and no unnecessary background. Keep the report substantially below 20 pages if the evidence allows.
