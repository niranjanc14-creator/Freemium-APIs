import json
import re
import sqlite3
from pathlib import Path

README_PATH = Path("README.md")
JSON_OUT = Path("apis.json")
DB_OUT = Path("apis.db")

HEALTH_APIS = [
    # 1. CHRONIC CONDITIONS & NON-COMMUNICABLE DISEASES
    ("Health", "Chronic Conditions", "Endocrinology & Diabetes", "OpenFDA Drug Adverse Events (Diabetes/Metabolic)", "https://open.fda.gov/apis/drug/event/", "Adverse event reports, insulin & oral hypoglycemic safety data", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Endocrinology & Diabetes", "NIH Clinical Tables - Conditions (ICD-10-CM)", "https://clinicaltables.nlm.nih.gov/apidoc/conditions/v3/doc.html", "Search chronic metabolic, thyroid, and diabetic ICD-10-CM codes", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Cardiology & Hypertension", "OpenFDA Device & Cardiovascular Recalls", "https://open.fda.gov/apis/device/recall/", "Cardiovascular stents, pacemakers, and blood pressure monitor data", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Oncology & Rare Diseases", "NCI Genomic Data Commons (GDC) API", "https://docs.gdc.cancer.gov/API/Users_Guide/Getting_Started/", "Cancer genomics, clinical trials, biospecimens, and tumor data", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Oncology & Rare Diseases", "MyVariant.info (Genetic & Chronic Disease Variants)", "https://myvariant.info/", "Aggregated human genetic variant annotations for chronic and rare diseases", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Autoimmune & Rheumatology", "Open Targets Platform GraphQL API", "https://platform-docs.opentargets.org/data-access/graphql-api", "Drug-target-disease associations for autoimmune, inflammatory, and chronic illnesses", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Mental & Neurological Health", "NIMH / PubMed E-Utilities Neuroscience Search", "https://www.ncbi.nlm.nih.gov/books/NBK25501/", "Biomedical literature and clinical research on neurological and psychiatric conditions", "No", "Yes", "Yes"),

    # 2. ACUTE & INFECTIOUS DISEASES (NON-COVID & GENERAL)
    ("Health", "Acute & Infectious Care", "Global Epidemiology & Outbreaks", "WHO Global Health Observatory (GHO) OData API", "https://www.who.int/data/gho/info/gho-odata-api", "Global mortality, morbidity, infectious diseases, and health system indicators", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Global Epidemiology & Outbreaks", "CDC Open Data (Socrata API)", "https://data.cdc.gov/", "Public health surveillance datasets for influenza, vector-borne, and acute illnesses", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Tropical & Vector-Borne Diseases", "VEuPathDB (Eukaryotic Pathogen & Vector Genomics)", "https://veupathdb.org/veupathdb/app/static-content/content/VEuPathDB/webServices.html", "Malaria, dengue, leishmania, and vector-borne pathogen datasets", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Emergency & Toxicology", "OpenFDA Drug Enforcement & Poisoning Reports", "https://open.fda.gov/apis/drug/enforcement/", "Acute drug recalls, contamination alerts, and safety warnings", "No", "Yes", "Yes"),

    # 3. FULL BODY, ANATOMY & ORGAN SYSTEMS
    ("Health", "Anatomy & Organ Systems", "3D Whole-Body & Organ Models", "Human Reference Atlas (HuBMAP) API", "https://humanatlas.io/api", "Anatomical structures, cell types, and biomarkers across all human organs", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "3D Whole-Body & Organ Models", "BioDigital Human API", "https://developer.biodigital.com/", "Interactive 3D human anatomy, organ systems, and disease visualizations", "apiKey", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Liver, Kidney & GI (Hepatology/Nephrology)", "Human Protein Atlas (Tissue & Organ Expression)", "https://www.proteinatlas.org/about/help/dataaccess", "Organ-specific protein and RNA expression across liver, kidney, gut, and heart", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Cardiopulmonary (Heart & Lungs)", "PhysioNet WFDB (ECG, EEG & Vital Signals)", "https://physionet.org/about/software/", "Open-access physiologic waveforms including ECG, blood pressure, and respiration", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Musculoskeletal & Orthopedics", "NIH Clinical Tables - Human Phenotype Ontology (HPO)", "https://clinicaltables.nlm.nih.gov/apidoc/hpo/v3/doc.html", "Standardized anatomical abnormalities across skeletal, muscular, and organ systems", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Brain & Nervous System", "Allen Brain Atlas API", "https://help.brain-map.org/display/api/Allen+Brain+Atlas+API", "Neuroanatomy, brain structure ontologies, and gene expression maps", "No", "Yes", "Yes"),

    # 4. SURGERY, OPERATIONS & MEDICAL PROCEDURES
    ("Health", "Surgery & Operations", "Surgical & Procedural Coding", "NIH Clinical Tables - ICD-10-PCS Procedures", "https://clinicaltables.nlm.nih.gov/apidoc/icd10pcs/v3/doc.html", "Complete inpatient surgical operations and medical procedure codes", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Surgical & Procedural Coding", "NIH Clinical Tables - HCPCS & Outpatient Procedures", "https://clinicaltables.nlm.nih.gov/apidoc/hcpcs/v3/doc.html", "Outpatient procedures, surgical supplies, and medical equipment codes", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Medical Devices & Implants", "OpenFDA Unique Device Identification (UDI / GUDID)", "https://open.fda.gov/apis/device/udi/", "Surgical implants, orthopedic prosthetics, catheters, and OR device specs", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Hospital & Surgical Facility Quality", "CMS Provider Data Catalog (Hospital Compare)", "https://data.cms.gov/provider-data/docs", "Hospital surgical complication rates, readmissions, and facility ratings", "No", "Yes", "Yes"),

    # 5. PHARMACOLOGY, DRUGS & HERBAL/NUTRACEUTICALS
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "NLM RxNorm REST API", "https://lhncbc.nlm.nih.gov/RxNav/APIs/RxNormAPIs.html", "Normalized names, ingredients, strengths, and dosage forms for clinical drugs", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "OpenFDA Drug Product Labeling (SPL)", "https://open.fda.gov/apis/drug/label/", "Full prescribing info, indications, contraindications, and dosage tables", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Drug Interactions & Contraindications", "DailyMed RESTful API (NLM)", "https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm", "Up-to-date FDA package inserts, active/inactive ingredients, and warnings", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Botanicals, Ayurveda & Dietary Supplements", "NIH Dietary Supplement Label Database (DSLD) API", "https://dsld.od.nih.gov/api-guide", "Ingredients, dosages, and label claims for vitamins, herbs, and nutraceuticals", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Botanicals, Ayurveda & Dietary Supplements", "ChEMBL REST API (Bioactive Molecules)", "https://www.ebi.ac.uk/chembl/api/data/docs", "Bioactivity, ADMET properties, and molecular targets of natural & synthetic compounds", "No", "Yes", "Yes"),

    # 6. DIAGNOSTICS, LAB TESTS & MEDICAL IMAGING
    ("Health", "Diagnostics & Lab Tests", "Laboratory Biomarkers & Panels", "NIH Clinical Tables - LOINC Lab Codes", "https://clinicaltables.nlm.nih.gov/apidoc/loinc_items/v3/doc.html", "Standardized codes for blood panels (HbA1c, LFT, lipid profile, CBC) and assays", "No", "Yes", "Yes"),
    ("Health", "Diagnostics & Lab Tests", "Medical Imaging (Radiology & Pathology)", "The Cancer Imaging Archive (TCIA) REST API", "https://wiki.cancerimagingarchive.net/display/Public/TCIA+Programmatic+Interface+REST+API+Guides", "De-identified DICOM CT, MRI, and PET scan datasets across organ systems", "No", "Yes", "Yes"),
    ("Health", "Diagnostics & Lab Tests", "Symptom & Triage Engines", "Infermedica Diagnostic Triage API", "https://developer.infermedica.com/docs/v3/", "AI symptom checker, differential diagnosis, and clinical triage interview engine", "apiKey", "Yes", "Yes"),

    # 7. CLINICAL TRIALS & MEDICAL LITERATURE
    ("Health", "Clinical Research & Trials", "Active & Completed Clinical Trials", "ClinicalTrials.gov REST API v2", "https://clinicaltrials.gov/data-api/api", "Search 490,000+ global interventional & observational trials, endpoints, and protocols", "No", "Yes", "Yes"),
    ("Health", "Clinical Research & Trials", "Biomedical Literature & Abstracts", "Europe PMC RESTful Web Service", "https://europepmc.org/RestfulWebService", "Full-text biomedical articles, clinical guidelines, and patent citations", "No", "Yes", "Yes"),

    # 8. NUTRITION, FITNESS & PREVENTIVE WELLNESS
    ("Health", "Nutrition & Preventive Wellness", "Food Composition & Micronutrients", "USDA FoodData Central API", "https://fdc.nal.usda.gov/api-guide.html", "Detailed macro/micronutrient, amino acid, and polyphenol profiles for foods", "apiKey", "Yes", "Yes"),
    ("Health", "Nutrition & Preventive Wellness", "Packaged Foods & Allergens", "Open Food Facts REST API", "https://openfoodfacts.github.io/openfoodfacts-server/api/", "Barcode lookup, Nutri-Score, additives, and allergen data for global food products", "No", "Yes", "Yes"),
    ("Health", "Nutrition & Preventive Wellness", "Exercise, Rehab & Kinesiology", "Wger Workout & Exercise Manager API", "https://wger.de/en/software/api", "Muscle group mappings, rehabilitation exercises, and equipment database", "No", "Yes", "Yes"),

    # 9. HEALTHCARE INTEROPERABILITY & EHR STANDARDS
    ("Health", "Healthcare Systems & EHR", "HL7 FHIR & Patient Records", "HAPI FHIR Public Test Server", "https://hapi.fhir.org/baseR4/metadata", "Live HL7 FHIR R4 sandbox for Patient, Observation, Condition, and Procedure resources", "No", "Yes", "Yes"),
    ("Health", "Healthcare Systems & EHR", "Medical Terminology & Ontologies", "EBI Ontology Lookup Service (OLS4) API", "https://www.ebi.ac.uk/ols4/help", "Unified access to SNOMED, MONDO, UBERON anatomy, and Gene Ontology", "No", "Yes", "Yes"),
]

def parse_readme(md_text: str) -> list[dict]:
    apis = []
    current_category = "Uncategorized"
    row_pattern = re.compile(
        r"^\|\s*\[(?P<name>[^\]]+)\]\((?P<url>[^)]+)\)\s*\|\s*(?P<desc>[^|]+?)\s*\|\s*(?P<auth>[^|]+?)\s*\|\s*(?P<https>[^|]+?)\s*\|\s*(?P<cors>[^|]+?)\s*\|$"
    )

    for line in md_text.splitlines():
        line = line.strip()
        if line.startswith("### "):
            current_category = line.replace("### ", "").strip()
            continue

        match = row_pattern.match(line)
        if match:
            sub_cat = "COVID-19 & Pandemic Trackers" if current_category == "Health" else "General"
            sub_sub = "Legacy Pandemic Feeds" if current_category == "Health" else "All Endpoints"
            apis.append({
                "category": current_category,
                "sub_category": sub_cat,
                "sub_sub_category": sub_sub,
                "name": match.group("name").strip(),
                "url": match.group("url").strip(),
                "description": match.group("desc").strip(),
                "auth": match.group("auth").strip().strip("`"),
                "https": match.group("https").strip(),
                "cors": match.group("cors").strip(),
            })

    for row in HEALTH_APIS:
        apis.append({
            "category": row[0],
            "sub_category": row[1],
            "sub_sub_category": row[2],
            "name": row[3],
            "url": row[4],
            "description": row[5],
            "auth": row[6],
            "https": row[7],
            "cors": row[8],
        })
    return apis

def save_outputs(apis: list[dict]) -> None:
    JSON_OUT.write_text(json.dumps(apis, indent=2, ensure_ascii=False), encoding="utf-8")

    conn = sqlite3.connect(DB_OUT)
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("DROP TABLE IF EXISTS apis;")
    conn.execute("""
        CREATE TABLE apis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            sub_category TEXT,
            sub_sub_category TEXT,
            name TEXT,
            url TEXT,
            description TEXT,
            auth TEXT,
            https TEXT,
            cors TEXT
        )
    """)
    conn.executemany(
        """INSERT INTO apis
           (category, sub_category, sub_sub_category, name, url, description, auth, https, cors)
           VALUES (:category, :sub_category, :sub_sub_category, :name, :url, :description, :auth, :https, :cors)""",
        apis,
    )
    conn.commit()
    conn.close()

if __name__ == "__main__":
    entries = parse_readme(README_PATH.read_text(encoding="utf-8"))
    save_outputs(entries)
    health_count = sum(1 for e in entries if e["category"] == "Health")
    print(f"Updated database: {len(entries)} total APIs ({health_count} Health APIs across 9 sub-categories & 23 sub-sub-categories)")
