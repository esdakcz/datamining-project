# Database connection status

## Completed

- INCB IDS, schedule, CAS, PubChem CID, and InChIKey were retained for eight pilot substances.
- The join order and exact identifier rules were defined.
- The AOP node IDs are available for the two comparison pathways.
- One ChEMBL molecule identity was independently confirmed for cocaine (CHEMBL370805); this is not yet a target or AOP connection.

## Not yet claimed

No CTD record counts and no ChEMBL target/activity counts are reported yet. The fields are intentionally marked `query pending` in `db_query_manifest.csv`; this prevents unverified database results from entering the report.

## Connectivity check

`fetch_database_connections.py` was run, but direct local HTTPS requests were refused by the execution environment. The resulting `query_failed` rows are retained as audit records and must not be interpreted as database negatives. The earlier ChEMBL cocaine identity confirmation came from the official web source and remains documented in the prior log.

## Next extraction

Run the manifest for the eight pilot substances, save raw JSON/TSV responses under `data/raw/`, and create one row per verified connection in `experiment/connection_evidence.csv`. Each row must include the query URL, retrieval date, identifier match type, source record ID, and evidence note.
