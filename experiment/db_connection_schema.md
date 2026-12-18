# Step 3: database connection schema

## Join order

`INCB IDS/CAS → PubChem CID/InChIKey → CTD chemical identifier → CTD gene/phenotype/disease/pathway record`

`PubChem CID/InChIKey → ChEMBL molecule or UniChem cross-reference → ChEMBL target/mechanism/activity record`

## Join rules

1. Use PubChem CID and InChIKey as the primary chemical anchors.
2. Preserve INCB IDS code and schedule for every row.
3. Prefer exact structure cross-references; do not merge salts, stereoisomers, mixtures, or unresolved mappings silently.
4. Keep CTD and ChEMBL rows separate until the same chemical identifier and target/gene identifier are confirmed.
5. Map proteins to gene identifiers only through an explicit cross-reference and record the mapping source.
6. A shared target or pathway is an overlap signal, not proof of synergy, additivity, antagonism, or clinical risk.

## Current pilot

The eight pilot substances in `data/pilot_substances.csv` were selected from the supplied INCB–PubChem workbook because their CID and InChIKey fields are populated and their identities are comparatively unambiguous. This is a data-connectivity pilot, not a prevalence estimate for all controlled substances.

## Required output per record

`INCB_ID, schedule, name, PubChem_CID, InChIKey, CTD_identifier, CTD_record_type, gene_or_disease_id, ChEMBL_ID, target_id, assay_or_mechanism_id, source_url, retrieval_date, match_status, evidence_note`
