"""Fetch reproducible PubChem and ChEMBL pilot records.

CTD is recorded as a separate manual/download step because its bulk files are large;
no CTD absence is inferred from a failed web request.
"""
import csv, json, os, time
from urllib.parse import quote
from urllib.request import Request, urlopen

ROOT = os.path.dirname(os.path.dirname(__file__))
PILOT = os.path.join(ROOT, "data", "pilot_substances.csv")
RAW = os.path.join(ROOT, "data", "raw")
OUT = os.path.join(ROOT, "experiment", "connection_evidence.csv")
os.makedirs(RAW, exist_ok=True)

def get_json(url):
    req = Request(url, headers={"User-Agent": "datamining-project/1.0"})
    with urlopen(req, timeout=30) as r:
        return json.load(r)

rows = []
with open(PILOT, newline="", encoding="utf-8-sig") as f:
    for item in csv.DictReader(f):
        cid = item["pubchem_cid"]
        name = item["name"]
        pub_url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/property/CanonicalSMILES,IsomericSMILES,InChI,InChIKey,Title/JSON"
        try:
            data = get_json(pub_url)
            with open(os.path.join(RAW, f"pubchem_{cid}.json"), "w", encoding="utf-8") as out:
                json.dump(data, out, indent=2)
            rows.append({**item, "source_db":"PubChem", "source_record_id":cid,
                         "record_type":"structure_identity", "join_identifier":"CID/InChIKey",
                         "claim_status":"confirmed", "source_url":pub_url,
                         "notes":"PubChem identity response saved; no target or AOP claim."})
        except Exception as exc:
            rows.append({**item, "source_db":"PubChem", "source_record_id":cid,
                         "record_type":"structure_identity", "join_identifier":"CID",
                         "claim_status":"query_failed", "source_url":pub_url,
                         "notes":repr(exc)})
        chem_url = f"https://www.ebi.ac.uk/chembl/api/data/molecule.json?pref_name__iexact={quote(name)}"
        try:
            data = get_json(chem_url)
            with open(os.path.join(RAW, f"chembl_molecule_{name.lower()}.json"), "w", encoding="utf-8") as out:
                json.dump(data, out, indent=2)
            rows.append({**item, "source_db":"ChEMBL", "source_record_id":"",
                         "record_type":"molecule_search", "join_identifier":"name; verify structure",
                         "claim_status":"requires_structure_check", "source_url":chem_url,
                         "notes":"Search response saved; do not accept name-only matches."})
        except Exception as exc:
            rows.append({**item, "source_db":"ChEMBL", "source_record_id":"",
                         "record_type":"molecule_search", "join_identifier":"name",
                         "claim_status":"query_failed", "source_url":chem_url,
                         "notes":repr(exc)})
        time.sleep(0.2)

fields = ["ids_code","schedule","name","pubchem_cid","inchi_key","source_db","source_record_id","record_type","join_identifier","claim_status","source_url","notes"]
with open(OUT, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields)
    w.writeheader(); w.writerows({k:r.get(k,"") for k in fields} for r in rows)
print(f"Wrote {len(rows)} evidence rows to {OUT}")
