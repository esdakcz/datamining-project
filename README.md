# Controlled-substance neurotoxicity network pilot

This research-only project organizes an identifier-based review of eight substances in a supplied educational INCB–PubChem extract. It records PubChem identity coverage and two AOP-Wiki mechanistic scaffolds, then assesses whether the available evidence supports substance-to-pathway links. It is not clinical guidance.

## Repository layout

- `data/`: curated substance identities, combination-evidence row, source workbook, and saved PubChem/ChEMBL response files.
- `experiment/`: frozen evidence tables, AOP and AO-selection rationale, database query manifest/status, connection maps, figures, and analysis scripts.
- `skill/`: report-writing constraints, Solar Pro 4 prompt, and local execution instructions.
- `report/final_report_datamining.docx`: English final report.
- `backup_before_submission/`: superseded drafts and auxiliary files retained for audit; these are not authoritative submission outputs.

## Databases and evidence

PubChem CID/InChIKey records establish pilot chemical identity. AOP-Wiki supplies AOP 10 (AO 613, epileptic seizure) and AOP 3 (AO 896, parkinsonian motor deficits) node structures; AO 613 is the selected endpoint and AO 896 is a comparator. The saved ChEMBL files are molecule-search responses and require structure verification before any target inference. CTD row-level extraction and verified ChEMBL target/activity rows are incomplete. Query failures and missing rows are not negative evidence.

Clonazepam and diazepam are retained only as a shared-system prioritization hypothesis based on individual GABA-A pharmacology. The evidence does not establish an AOP 10 connection or a mixture effect. Synergy, additivity, antagonism, and clinical risk are not demonstrated.

## Reproduce the documented workflow

Use Python 3 with the packages listed/imported by the scripts (notably `python-docx` and `matplotlib`). From the repository root:

1. Inspect `data/pilot_substances.csv`, `data/candidate_combination_evidence.csv`, and `experiment/connection_evidence.csv` alongside the files in `data/raw/`.
2. Read `experiment/aop_network_evidence.csv`, `experiment/ao_candidate_evidence.csv`, the rationale/status Markdown files, and the query manifest. Interpret the frozen evidence; do not treat failed or pending CTD/ChEMBL requests as database negatives.
3. Existing figures are in `experiment/figures/`. `experiment/create_figures.py` describes their generation from frozen tables; running it is optional and may replace figures.
4. `report/build_report.py` generates `report/report.docx` from local files. It is a report-generation script, not a substitute for checking the source evidence. The submitted report is `report/final_report_datamining.docx`.
5. `skill/solar_pro4_execution.md` contains the Solar Pro 4 handoff procedure. Any regenerated report must preserve the missing-data and interaction limitations above.

The reported analysis is a connectivity pilot, not a complete CTD/ChEMBL network analysis. No new data are included beyond the saved local files.
