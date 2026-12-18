# Database-use decision

| Database | Role | Use status | Limitation |
|---|---|---|---|
| INCB–PubChem workbook | Controlled-substance identity, IDS, schedule, CID, InChIKey | primary | Educational curated extract, not the complete database |
| AOP-Wiki | AO, MIE, KE, KER, evidence level, AOP structure | primary | Mechanistic scaffold; not substance-specific mixture evidence |
| CTD | Chemical–gene/protein–disease/phenotype links | required next source | Bulk data/query access must be recorded with exact release/date |
| ChEMBL | Molecule–target–assay/mechanism support | auxiliary; attempted | Local HTTPS access was refused during batch retrieval; failure is not interpreted as no record |

ChEMBL remains an optional corroborating source. The project remains valid without it if the CTD joins and supplied PubChem identifiers are fully documented. If ChEMBL becomes available, its records should strengthen target/action evidence but should not change the AO without a documented decision.
