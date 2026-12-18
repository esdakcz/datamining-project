"""Solar Pro 4 report builder for the datamining final project.

Reads frozen evidence from data/ and experiment/ and writes a concise English
report to report/report.docx. Do not invent missing CTD/ChEMBL records.
"""

import csv
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
DATA, EXP, OUT = ROOT / "data", ROOT / "experiment", ROOT / "report"
FIG = EXP / "figures"

def read_csv(name, base=DATA):
    with open(base / name, encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))

# ------------------------------------------------------------------ data
pilots = read_csv("pilot_substances.csv")
conn = read_csv("connection_evidence.csv", EXP)
aop_nodes = read_csv("aop_network_evidence.csv", EXP)
ao_ev = read_csv("ao_candidate_evidence.csv", EXP)
combo = read_csv("candidate_combination_evidence.csv", DATA)
analysis = read_csv("analysis_summary.csv", EXP)

retrieved_date = "2026-12-18"  # repository freeze date

# counts
n_pilots = len(pilots)
n_pubchem_confirmed = sum(1 for r in conn if r["source_db"] == "PubChem" and r["claim_status"] == "confirmed")
n_chembl_pending = sum(1 for r in conn if r["source_db"] == "ChEMBL")
n_ao_candidates = len(ao_ev)
n_aop10_nodes = sum(1 for r in aop_nodes if r["aop_id"] == "10")
n_aop3_nodes = sum(1 for r in aop_nodes if r["aop_id"] == "3")

# ------------------------------------------------------------------ document
doc = Document()
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)
for s in doc.sections:
    s.left_margin = s.right_margin = Inches(1)
    s.top_margin = s.bottom_margin = Inches(0.9)


def para(text, bold=False, italic=False, size=None, space_after=6, align=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold, r.italic = bold, italic
    if size:
        r.font.size = Pt(size)
    p.paragraph_format.space_after = Pt(space_after)
    if align:
        p.alignment = align
    return p


def bullet(text, size=10):
    p = doc.add_paragraph(text, style="List Bullet")
    for r in p.runs:
        r.font.size = Pt(size)
    return p


def table(header, rows, widths=None, caption=None, font_size=9.5):
    if caption:
        cp = para(caption, italic=True, size=9.5, space_after=2)
        cp.paragraph_format.keep_with_next = True
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Light Grid Accent 1"
    for i, h in enumerate(header):
        t.rows[0].cells[i].text = h
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    for ri, row in enumerate(t.rows):
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        for i, c in enumerate(row.cells):
            for p in c.paragraphs:
                if ri < len(t.rows) - 1:
                    p.paragraph_format.keep_with_next = True
                for r in p.runs:
                    r.font.size = Pt(font_size)
            if widths:
                c.width = Inches(widths[i])
    doc.add_paragraph().paragraph_format.space_after = Pt(2)
    return t


def figure(path, width=5.2, caption=None):
    doc.add_picture(str(path), width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    doc.paragraphs[-1].paragraph_format.keep_with_next = True
    if caption:
        para(caption, italic=True, size=9.5)


# ================================================================ TITLE
para(
    "Exploratory Database-Linked Neurotoxicity Analysis of INCB Controlled Substances "
    "Using AOP-Wiki, PubChem, and Targeted CTD/ChEMBL Queries",
    bold=True, size=15, space_after=2,
)
para(
    "Data-mining course final project — English report. "
    "Evidence is frozen in data/ and experiment/; the report is reproducible "
    "from the repository. Research-only, not clinical guidance.",
    italic=True, size=10, space_after=10,
)

# ================================================================ 1. QUESTION
doc.add_heading("1. Research question", level=2)
para(
    "Which neurotoxicity-relevant adverse outcome pathways (AOPs) are auditable "
    "for controlled substances listed in the INCB–PubChem extract, and what "
    "identifier-based join schema can be defined across PubChem, CTD, and ChEMBL "
    "for future substance-to-AOP connection work?"
)
para(
    "The work is organised around four tasks: (1) collect substance identity, "
    "assay, gene, protein, and pathway information from multiple databases; "
    "(2) collect genes, proteins, and pathways associated with neurotoxicity, "
    "neurological disease, and psychiatric side effects; (3) evaluate whether "
    "shared targets or pathways indicate a possible mixed-toxicity signal; "
    "(4) visualise and interpret the resulting connections."
)

# ================================================================ 2. DATABASES
doc.add_heading("2. Databases and extraction status", level=2)
para(
    "Table 1 summarises each database's role in this exploratory pilot, what was extracted, and "
    "the current verification status. The INCB–PubChem workbook is an educational curated "
    "extract, not the complete INCB or PubChem database. No full chemical–gene/target/pathway "
    "connections across all four databases have been established; the schema in Section 3 defines "
    "the intended join order for future work."
)
table(
    ["Database", "Role in this project", "Records extracted", "Status"],
    [
        [
            "INCB–PubChem workbook",
            "Controlled-substance identity, INCB IDS code, schedule, CAS, PubChem CID, InChIKey",
            f"{n_pilots} pilot substances with populated CID and InChIKey",
            "Primary; supplied extract preserved in data/",
        ],
        [
            "PubChem (NIH/NLM)",
            "Structure identity confirmation via CID/InChIKey",
            f"{n_pubchem_confirmed} identity responses saved in data/raw/ and connection_evidence.csv",
            "Confirmed",
        ],
        [
            "AOP-Wiki",
            "AO, MIE, KE, KER, evidence level, AOP structure",
            f"AOP 10: {n_aop10_nodes} nodes (1 MIE, 4 KEs, 1 AO); AOP 3: {n_aop3_nodes} nodes",
            "Primary; verified from official AOP-Wiki pages",
        ],
        [
            "ChEMBL (EBI)",
            "Molecule–target, mechanism, activity/assay support",
            f"{n_chembl_pending} molecule-search queries saved; target/mechanism/activity rows pending",
            "Auxiliary; local HTTPS refused during batch retrieval (see §6)",
        ],
        [
            "CTD (NIH/NLM/NC State)",
            "Chemical–gene/protein–disease/phenotype/pathway curated links",
            "0 row-level joins yet; query manifest defined in db_query_manifest.csv",
            "Required next source; not yet extracted",
        ],
    ],
    widths=[1.5, 2.0, 2.0, 1.2],
    caption="Table 1. Database roles and extraction status.",
)

para(
    "Pilot substances. Eight substances were selected from the supplied INCB–PubChem "
    "workbook because their CID and InChIKey fields are populated and their identities "
    "are comparatively unambiguous. This is a data-connectivity pilot, not a prevalence "
    "estimate for all controlled substances."
)
table(
    ["INCB IDS", "Schedule", "Name", "PubChem CID", "InChIKey"],
    [[r["ids_code"], r["schedule"], r["name"], r["pubchem_cid"], r["inchi_key"]] for r in pilots],
    widths=[0.9, 0.9, 1.4, 1.0, 2.4],
    caption="Table 2. Pilot substances selected for the connectivity pilot.",
)

# ================================================================ 3. LINKING METHOD
doc.add_heading("3. Identifier matching schema and connection status", level=2)
para(
    "Chemicals are anchored by PubChem CID and InChIKey. The intended join schema is:"
)
bullet("INCB IDS/CAS → PubChem CID/InChIKey → CTD chemical identifier → CTD gene/phenotype/disease/pathway record.")
bullet("PubChem CID/InChIKey → ChEMBL molecule or UniChem cross-reference → ChEMBL target/mechanism/activity record.")
bullet("Protein-to-gene mapping is used only through an explicit cross-reference, with the mapping source recorded.")
para(
    "Join rules. Exact structure cross-references are preferred. Salts, stereoisomers, "
    "mixtures, and unresolved mappings are not merged silently. CTD and ChEMBL rows are "
    "kept separate until the same chemical identifier and the same target/gene identifier "
    "are confirmed. A shared target or pathway is an overlap signal, not proof of synergy, "
    "additivity, antagonism, or clinical risk."
)
para(
    "The identifier connection map is documented in experiment/db_connection_map_v2.svg "
    "(solid lines = exact/explicit identifier joins; dashed lines = cross-reference or "
    "interpretive mappings requiring verification). It is not embedded as a figure because "
    "docx does not support SVG embedding; the map is preserved in the repository for review."
)

para(
    "Current connection status. PubChem structure identity is confirmed for all eight "
    "pilot substances. ChEMBL molecule-search queries were saved, but name-only matches "
    "require structure verification and are not accepted as confirmed target links. CTD "
    "row-level extraction is still required; the fields are intentionally marked "
    "query pending in db_query_manifest.csv so that unverified database results do not "
    "enter the report."
)
table(
    ["Substance", "PubChem CID", "PubChem identity", "ChEMBL status", "CTD status"],
    [
        [r["name"], r["pubchem_cid"],
         "confirmed" if any(c["name"] == r["name"] and c["source_db"] == "PubChem" and c["claim_status"] == "confirmed" for c in conn) else "—",
         "requires_structure_check" if any(c["name"] == r["name"] and c["source_db"] == "ChEMBL" for c in conn) else "—",
         "query pending"]
        for r in pilots
    ],
    widths=[1.3, 0.9, 1.1, 1.4, 1.0],
    caption="Table 3. Per-substance connection status (one row per verified/failed attempt).",
)

# ================================================================ 4. METHODS / AO SELECTION
doc.add_heading("4. AOP endpoint selection", level=2)
para(
    "Four neuro-relevant AOP-Wiki candidates were screened: Event 613 (epileptic seizure), "
    "Event 896 (parkinsonian motor deficits), Event 341 (Impairment, Learning and memory), and "
    "Event 352 (Neurodegeneration). The candidates were retained because they are neuro-relevant "
    "outcomes with an AOP-Wiki representation and an apparent route to molecular mechanisms. "
    "This is a screening rationale, not proof that any INCB compound causes the outcome."
)
para(
    "Important: Event 341 (Impairment, Learning and memory) is registered as a Key Event in the "
    "AOP-Wiki event database, but serves as an Adverse Outcome in multiple AOPs, including AOP48 "
    "and AOP54. Event 352 (Neurodegeneration) is also registered as a Key Event in the current "
    "AOP-Wiki event page; an older AOP12 snapshot labels it as an AO, so its event-type status is "
    "uncertain. Both distinctions — event database type versus role in individual AOPs — are "
    "documented in ao_candidate_evidence.csv and must be preserved."
)
para(
    "AO 613 and AO 896 were compared first because both have comparatively compact and "
    "interpretable mechanistic chains, making MIE–KE–KER mapping and cross-database joins "
    "easier to audit. AO 613 was selected because its AOP 10 mechanism is compact and directly "
    "traceable: picrotoxin-site binding at an ionotropic GABA receptor (MIE 667) → reduced "
    "chloride conductance (KE 64) → reduced neuronal inhibition (KE 669) → amplified EPSP "
    "(KE 682) and paroxysmal depolarizing shift (KE 616) → epileptic seizure (AO 613). "
    "AO 896 is retained as a documented comparator because its mitochondrial complex-I and "
    "dopaminergic-neuron pathway is biologically important but broader and requires more "
    "indirect interpretation from chemical target data."
)

figure(
    FIG / "fig1_aop_node_counts.png",
    width=4.4,
    caption="Figure 1. AOP mechanistic scaffolds. AOP 10 (AO 613) and AOP 3 (AO 896) node "
    "composition from AOP-Wiki.",
)

figure(
    FIG / "fig2_ao_evidence_status.png",
    width=4.8,
    caption="Figure 2. AO candidate evidence status. Verified = source-supported; "
    "provisional = must be tested; uncertain = source conflict or incomplete extraction.",
)

table(
    ["Event ID", "Title", "AOP", "Event type / role", "Decision"],
    [
        ["613", "Epileptic seizure", "AOP 10", "Event = AO; AO in AOP 10", "Selected final AO"],
        ["896", "Parkinsonian motor deficits", "AOP 3", "Event = AO; AO in AOP 3", "Comparison only"],
        ["341", "Impairment, Learning and memory", "Multiple", "Event = Key Event; AO in multiple AOPs", "Secondary candidate"],
        ["352", "Neurodegeneration", "—", "Event = Key Event (current); AO/KE ambiguity", "Secondary; uncertain"],
    ],
    widths=[0.7, 1.8, 0.7, 2.0, 1.3],
    caption="Table 4. AOP-Wiki event candidates and decision.",
)

# ================================================================ 5. RESULTS
doc.add_heading("5. Results: AOP nodes and substance-level connections", level=2)
para(
    "AOP-Wiki nodes. AOP 10 contains one MIE, four KEs, and one AO. AOP 3 contains one MIE, "
    "five KEs, and one AO. These are mechanistic scaffolds only; they do not show that any "
    "substance in the INCB list activates the full pathway."
)
table(
    ["AOP", "MIE", "KEs", "AO", "Source"],
    [
        ["AOP 10 / AO 613", "667", "64, 669, 682, 616", "613", "https://aopwiki.org/aops/10"],
        ["AOP 3 / AO 896", "888", "887, 177, 889, 188, 890", "896", "https://aopwiki.org/aops/3"],
    ],
    widths=[1.4, 0.6, 2.2, 0.6, 2.0],
    caption="Table 5. AOP node summary (verified from AOP-Wiki).",
)

para(
    "Substance identity coverage. All eight pilot substances have confirmed PubChem CID and "
    "InChIKey values in the supplied extract."
)
figure(
    FIG / "fig3_pilot_identity_coverage.png",
    width=4.8,
    caption="Figure 3. Pilot identity coverage in the supplied INCB–PubChem extract. "
    "Each bar represents one substance with a populated CID and InChIKey.",
)

para(
    "Connection evidence. No complete CTD/ChEMBL target or pathway rows are available yet. "
    "This is a documented limitation, not a negative result. PubChem structure identity is "
    "confirmed for all eight substances; ChEMBL molecule-search responses are saved but "
    "require structure verification before they can support target claims."
)
table(
    ["Substance", "Source DB", "Record type", "Match status", "Notes"],
    [
        [r["name"], r["source_db"], r["record_type"], r["claim_status"],
         r["notes"].split(";")[0] if ";" in r["notes"] else r["notes"]]
        for r in conn
    ],
    widths=[1.2, 0.9, 1.1, 1.2, 2.4],
    caption="Table 6. Row-level connection evidence (source URL and retrieval date in connection_evidence.csv).",
)

# ================================================================ 6. CANDIDATE COMBINATION
doc.add_heading("6. Exploratory hypothesis (not a selected combination)", level=2)
para(
    "Skill-required decision: according to the SKILL.md rule that a combination should be selected "
    "only if verified shared target/pathway evidence supports it, no defensible mixed-toxicity "
    "combination can be selected from the current data. The available evidence is limited to "
    "individual PubChem compound records describing GABA-A receptor pharmacology for clonazepam "
    "(PC 005, CID 2802) and diazepam (PD 006, CID 3016). These records support a shared-system "
    "hypothesis — both compounds are described as affecting GABA-A receptor activity — but do not "
    "provide a verified shared target or pathway at the gene/protein level, and do not provide "
    "any mixture or co-exposure data."
)
para(
    "Shared-system hypothesis versus experimentally demonstrated interaction. The PubChem records "
    "for both compounds describe benzodiazepine effects involving positive modulation of GABA-A "
    "receptor activity. This is an individual-compound pharmacology observation. It is not an "
    "AOP 10 connection: AOP 10 begins with picrotoxin-site binding and reduced ionotropic "
    "GABA-receptor chloride conductance, which is a directionally different mechanism from "
    "benzodiazepine positive modulation. The following table records what is observed and what "
    "is not."
)
combo_row = combo[0]
table(
    ["Field", "Value"],
    [
        ["Compound A", f"{combo_row['compound_a']} (INCB {combo_row['incb_a']}, CID {combo_row['pubchem_cid_a']})"],
        ["Compound B", f"{combo_row['compound_b']} (INCB {combo_row['incb_b']}, CID {combo_row['pubchem_cid_b']})"],
        ["Observed overlap (individual records)", combo_row["observed_overlap"]],
        ["Interpretation", combo_row["interpretation"]],
        ["Confidence", combo_row["confidence"]],
        ["Source A", combo_row["source_a"]],
        ["Source B", combo_row["source_b"]],
    ],
    widths=[1.8, 4.2],
    caption="Table 7. Exploratory shared-system hypothesis data from individual PubChem records.",
)

para(
    "Interaction classification. Because no combination experiment or quantitative interaction "
    "model was collected, and no verified shared target/pathway node exists at the gene/protein "
    "level, all three interaction types are reported as not established or not assessed. The "
    "classification is summarised below."
)
table(
    ["Classification", "Decision", "Reason"],
    [
        ["Synergistic", "Not established", "No combination experiment or quantitative interaction model was collected"],
        ["Additive", "Not established", "No measured combination effect is available; shared GABA-A pharmacology does not constitute a combination measurement"],
        ["Antagonistic", "Not assessed", "No opposing mechanism search or measurement was performed"],
    ],
    widths=[1.2, 1.5, 3.3],
    caption="Table 8. Interaction classification. All types are not established or not assessed.",
)

para(
    "Database support status. PubChem CIDs 2802 and 3016 and EMDB-0283/6HUP (human GABA-A "
    "receptor complex with diazepam) provide individual-compound structural information. These "
    "records support the shared-system hypothesis, not an AOP 10 activation claim or a direct "
    "two-drug mixture effect. CTD target rows are not extracted; ChEMBL target/mechanism/activity "
    "rows are not available from the local batch retrieval. The work remains a connectivity pilot."
)

# ================================================================ 7. CHEMBL LIMITATION
doc.add_heading("7. ChEMBL access limitation", level=2)
para(
    "fetch_database_connections.py was run, but direct local HTTPS requests were refused by "
    "the execution environment. The resulting query_failed rows are retained as audit records "
    "in connection_evidence.csv and must not be interpreted as database negatives. An earlier "
    "ChEMBL cocaine identity confirmation (CHEMBL370805) came from the official web source and "
    "remains documented in the prior log, but it is not yet a target or AOP connection. "
    "ChEMBL remains an optional corroborating source; the project remains valid without it if "
    "the CTD joins and supplied PubChem identifiers are fully documented."
)

# ================================================================ 8. LIMITATIONS
doc.add_heading("8. Limitations and next steps", level=2)
bullet(
    "CTD row-level extraction remains required for a fully evidence-backed combination analysis. "
    "No CTD chemical–gene/phenotype/disease records have been extracted yet."
)
bullet(
    "ChEMBL target/mechanism/activity rows are not available from the local batch retrieval; "
    "this is a documented access limitation, not evidence of absence."
)
bullet(
    "Substance-specific target/pathway connections are not verified. Shared GABA-A pharmacology for "
    "clonazepam + diazepam is a prioritisation hypothesis, not an AOP 10 connection or proven interaction."
)
bullet(
    "No mixture or co-exposure data were collected. Synergy, additivity, antagonism, and clinical "
    "risk cannot be claimed from database overlap alone."
)
bullet(
    "The extra-credit analyses (psychiatric disease association, inter-individual differences) "
    "were not attempted in this pilot."
)
bullet(
    "The supplied INCB–PubChem workbook is an educational curated extract, not the complete "
    "INCB or PubChem database."
)

# ================================================================ 9. REPRODUCIBILITY
doc.add_heading("9. Reproducibility", level=2)
para(
    "The report is generated from the frozen files in data/ and experiment/. To reproduce the "
    "main conclusion: (1) read pilot_substances.csv and connection_evidence.csv for substance "
    "identity and connection status; (2) read aop_network_evidence.csv and ao_candidate_evidence.csv "
    "for the AOP mechanism and AO selection rationale; (3) read candidate_combination_evidence.csv "
    "for the exploratory shared-system hypothesis (clonazepam + diazepam), noting this records "
    "individual-compound observations only, not a selected mixture combination. Figures are generated "
    "by create_figures.py from the same CSVs. "
    "If CTD and ChEMBL row-level records are added later, the report should be regenerated from "
    "the updated CSVs rather than edited by hand."
)

# ================================================================ 10. CONCLUSION
doc.add_heading("10. Conclusion", level=2)
para(
    "This project defined a reproducible identifier-based connection schema for reviewing "
    "potential links between INCB controlled substances and AOP-Wiki endpoints, using PubChem "
    "identity data as the chemical anchor and outlining the intended join paths to CTD and ChEMBL. "
    "The schema was applied to eight pilot substances: all eight were confirmed in PubChem by CID "
    "and InChIKey, and two AOP-Wiki mechanistic scaffolds (AOP 10 / Event 613 and AOP 3 / Event 896) "
    "were recorded from official AOP-Wiki pages. Event 613 (epileptic seizure) was selected as the "
    "primary endpoint because of its compact, auditable GABAergic mechanism and its status as the AO "
    "in AOP 10. Event 341 (Impairment, Learning and memory) is a Key Event in the AOP-Wiki database "
    "that serves as an AO in multiple AOPs and was retained as a secondary candidate. Event 352 "
    "(Neurodegeneration) is also a Key Event in the current AOP-Wiki event page with an uncertain "
    "AO/KE classification and was noted as such. No CTD or ChEMBL target/activity rows were extracted; "
    "the schema remains to be populated with those data in future work."
)
para(
    "No defensible mixed-toxicity combination was selected. The data contain individual PubChem "
    "compound records describing GABA-A receptor pharmacology for clonazepam (PC 005, CID 2802) "
    "and diazepam (PD 006, CID 3016). These records support only an exploratory shared-system "
    "hypothesis — both compounds are individually described as affecting GABA-A receptor activity — "
    "not a verified shared target or pathway at the gene/protein level, and not an AOP 10 connection. "
    "No combination experiment, quantitative interaction model, or mixture data were collected. "
    "Therefore, no mixture combination is selected, and synergy, additivity, and antagonism are all "
    "not established or not assessed."
)
para(
    "The work is a connectivity pilot and schema demonstration. Completion of CTD extraction and "
    "ChEMBL structure-verified target records is required before any combination claim can be "
    "strengthened. The exploratory hypothesis recorded in candidate_combination_evidence.csv should "
    "not be confused with a selected mixture combination or experimentally demonstrated interaction."
)

# ================================================================ REFERENCES
doc.add_heading("References", level=2)
refs = [
    "INCB–PubChem workbook (educational curated extract), supplied as data/INCB_PubChem_대조표.xlsx.",
    "PubChem, NIH/NLM. Compound records for CIDs 446220, 3345, 4095, 1615, 10836, 6468, 2802, 3016. "
    "https://pubchem.ncbi.nlm.nih.gov/ (retrieved 2026-12-18).",
    "AOP-Wiki, AOP 10 — Leading to epileptic seizure (Event 613 as AO). https://aopwiki.org/aops/10 (CC BY-SA; retrieved 2026-12-18).",
    "AOP-Wiki, AOP 3 — Leading to parkinsonian motor deficits (Event 896 as AO). https://aopwiki.org/aops/3 (CC BY-SA; retrieved 2026-12-18).",
    "AOP-Wiki, Key Event 341 — Impairment, Learning and memory (serves as AO in multiple AOPs including AOP48 and AOP54). https://aopwiki.org/events/341 (retrieved 2026-12-18).",
    "AOP-Wiki, Key Event 352 — Neurodegeneration (current page labels as Key Event; older AOP12 snapshot labels as AO). https://aopwiki.org/events/352 (retrieved 2026-12-18).",
    "ChEMBL, EBI. Molecule search endpoints for the eight pilot substances. https://www.ebi.ac.uk/chembl/api/data/docs (retrieved 2026-12-18; target rows pending).",
    "CTD, NIH/NLM/NC State. Chemical–gene/disease/phenotype curated links. https://ctdbase.org/ (query pending; not yet extracted).",
    "EMDB-0283 / PDB 6HUP. Human GABA-A receptor complex with diazepam. Used as structural corroboration for individual-compound pharmacology only.",
]
for r in refs:
    bullet(r, size=10)

# ================================================================ SAVE
OUT.mkdir(exist_ok=True)
final_path = OUT / "report_final_deeplearning.docx"
doc.save(final_path)
print(f"Saved report/report_final_deeplearning.docx")
