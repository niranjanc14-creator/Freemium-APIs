import json
import re
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

INDIA_DEEP_EXPANSION = [
    # --- GOVERNMENT (Legislation, Census/MoSPI, Civic/UMANG/EPFO, State Portals, Courts) ---
    ("Government", "Legislation & Parliamentary", "Bills, Voting Records & Legal Codes", "India Code Central & State Acts Repository", "https://www.indiacode.nic.in/", "Full text of all Central and State Acts, ordinances, subordinate legislation, and gazette notifications", "No", "Yes", "Yes"),
    ("Government", "Legislation & Parliamentary", "Bills, Voting Records & Legal Codes", "Digital Sansad (Lok Sabha & Rajya Sabha) Open Data", "https://sansad.in/", "Indian Parliamentary debates, bills introduced/passed, MP attendance, and committee reports", "No", "Yes", "Yes"),
    ("Government", "Legislation & Parliamentary", "Judiciary & Court Records", "eCourts India & NJDG Case Status API", "https://njdg.ecourts.gov.in/", "Supreme Court, High Courts, and District Court CNR case status, cause lists, and judgments", "apiKey", "Yes", "Yes"),
    ("Government", "Census & National Statistics", "Population & Socioeconomic Data", "MoSPI eSankhyiki National Statistics API", "https://esankhyiki.mospi.gov.in/", "Official CPI/WPI inflation, GDP, IIP industrial production, PLFS employment, and ASI datasets", "No", "Yes", "Yes"),
    ("Government", "Census & National Statistics", "Population & Socioeconomic Data", "Census of India & Registrar General Data Portal", "https://censusindia.gov.in/", "State, district, sub-district, and village-level demographic, literacy, and migration tables", "No", "Yes", "Yes"),
    ("Government", "Civic & Public Services", "Unified Citizen Services (UMANG / e-District)", "UMANG (Unified Mobile Application for New-age Governance)", "https://web.umang.gov.in/", "Unified API gateway for EPFO, DigiLocker, PAN, NPS, gas booking, and state e-District certificates", "OAuth", "Yes", "Yes"),
    ("Government", "Civic & Public Services", "Unified Citizen Services (UMANG / e-District)", "EPFO (Employees Provident Fund) UAN & Passbook API", "https://www.epfindia.gov.in/", "Member UAN verification, PF passbook balance, establishment ECR, and claim status", "OAuth", "Yes", "Yes"),
    ("Government", "National Open Data Portals", "State & Municipal Open Data", "Andhra Pradesh & Telangana Open Data Portals", "https://data.telangana.gov.in/", "State-level open datasets for agriculture, irrigation, health, MSMEs, and municipal services", "No", "Yes", "Yes"),

    # --- HEALTH (e-RaktKosh Blood Bank, CTRI Clinical Trials, CDSCO, U-WIN, e-Sanjeevani, NOTTO) ---
    ("Health", "Acute & Infectious Care", "Emergency & Toxicology", "e-RaktKosh National Blood Bank Availability API", "https://www.eraktkosh.in/", "Real-time blood group stock availability across licensed Indian blood banks by state & district", "No", "Yes", "Yes"),
    ("Health", "Clinical Research & Trials", "Active & Completed Clinical Trials", "CTRI (Clinical Trials Registry - India) ICMR API", "https://ctri.nic.in/", "Prospective registry of all clinical trials, Ayurveda trials, and bioavailability studies in India", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "CDSCO SUGAM Approved Drugs & Medical Devices Portal", "https://cdscoonline.gov.in/", "Central Drugs Standard Control Organisation approved new drugs, FDCs, and import licenses", "No", "Yes", "Yes"),
    ("Health", "Healthcare Systems & EHR", "HL7 FHIR & Patient Records", "e-Sanjeevani National Telemedicine & HWC API", "https://esanjeevani.mohfw.gov.in/", "ABDM-integrated Indian OPD teleconsultation, e-prescription, and Health & Wellness Centre APIs", "OAuth", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Hospital & Surgical Facility Quality", "NOTTO (National Organ & Tissue Transplant Registry)", "https://notto.abdm.gov.in/", "Indian organ donation pledge, transplant hospital registry, and tissue allocation standards", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Cardiology & Hypertension", "India Hypertension Control Initiative (IHCI) & NHP Data", "https://www.nhp.gov.in/", "National Health Portal disease advisories, cardiovascular screening, and state health profiles", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "3D Whole-Body & Organ Models", "ICMR-NIN & AIIMS Indian Anthropometric Reference Data", "https://www.nin.res.in/", "Indian population growth charts, BMI standards, and organ reference measurements", "No", "Yes", "Yes"),

    # --- FINANCE & CURRENCY (AMFI Mutual Funds, NPCI BBPS/e-RUPI, Income Tax, CIBIL, NSE Option Chain) ---
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "AMFI Mutual Fund Daily NAV Open API (mfapi.in)", "https://api.mfapi.in/mf", "Zero-auth REST JSON API for historical and daily NAVs of all Indian mutual fund schemes", "No", "Yes", "Yes"),
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "NSDL & CDSL Corporate Bond, ISIN & Demat Feeds", "https://www.nsdl.co.in/", "Indian ISIN security master, FPI investment limits, and sovereign gold bond schedules", "No", "Yes", "Yes"),
    ("Finance", "Payments & Billing", "Gateways, Checkout & UPI", "NPCI Bharat BillPay (BBPS) & UPI Autopay API", "https://www.npci.org.in/what-we-do/bharat-billpay/product-overview", "Fetch and pay Indian electricity, water, gas, DTH, broadband, and loan EMI bills via BBPS", "apiKey", "Yes", "Yes"),
    ("Finance", "Payments & Billing", "Gateways, Checkout & UPI", "Cashfree & PayU India Payments + Payouts API", "https://docs.cashfree.com/reference/", "UPI intent/QR, instant IMPS/NEFT bank payouts, Penny Drop bank verification, and subscriptions", "apiKey", "Yes", "Yes"),
    ("Finance", "Banking & Open Finance", "Account Aggregation & Bank Codes", "CIBIL / Experian India Credit Bureau & KYC API", "https://www.transunioncibil.com/", "Consumer credit score, commercial CIR report, and loan eligibility verification in India", "OAuth", "Yes", "Yes"),
    ("Finance", "Financial Data & Analytics", "Market Feeds & Portfolio Tools", "Income Tax India & GST Analytics (ClearTax / Sandbox)", "https://developer.sandbox.co.in/", "Indian PAN, TAN, GST return status, TDS verification, and MCA compliance REST APIs", "apiKey", "Yes", "Yes"),

    # --- AI & MACHINE LEARNING (Krutrim, BharatGPT, Indic OCR, Bhashini) ---
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Ola Krutrim Cloud Indic LLM & Inference API", "https://cloud.olakrutrim.com/", "Indian sovereign foundational LLMs trained on 22 Indian languages and English", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Computer Vision & OCR", "Image Recognition, Face & OCR", "HyperVerge & Signzy Indian KYC OCR API", "https://documentation.hyperverge.co/", "Extract and verify text/faces from Aadhaar, PAN, Voter ID, Passport, and Indian RC cards", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "NLP & Text Analytics", "Sentiment, Entities & Language Models", "AI4Bharat IndicNLP & Transliteration API", "https://ai4bharat.iitm.ac.in/", "Roman-to-Indic script transliteration, NER, and sentiment analysis for 12+ Indian languages", "No", "Yes", "Yes"),

    # --- TRANSPORTATION & VEHICLE (IRCTC, RedBus, DigiYatra, VAHAN, Sarathi, FASTag) ---
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "IRCTC & Indian Railways PNR / Seat / Train API", "https://www.irctc.co.in/", "Indian train routes, fare enquiry, PNR confirmation status, and coach position data", "apiKey", "Yes", "Yes"),
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "BMTC, BEST, TSRTC & APSRTC State Bus GTFS Feeds", "https://data.gov.in/", "Indian state road transport corporation bus stops, routes, and intercity schedules", "No", "Yes", "Yes"),
    ("Transportation", "Micromobility & EV Charging", "Bike-Share & EV Charger Networks", "Bureau of Energy Efficiency (BEE) EV Yatra India API", "https://evyatra.beeindia.gov.in/", "Official Government of India public EV charging station locations, tariffs & availability", "No", "Yes", "Yes"),
    ("Vehicle", "Automotive Specs & VIN Lookup", "Vehicle Decoding, Recalls & Trims", "SIAM & VAHAN Indian Automobile Sales & EV Dashboard", "https://vahan.parivahan.gov.in/vahan4dashboard/", "State/RTO-wise monthly vehicle registrations split by fuel (EV, Hybrid, Petrol, Diesel, CNG)", "No", "Yes", "Yes"),

    # --- WEATHER & ENVIRONMENT (IMD, CPCB, Central Water Commission, FSI Forest, ISRO) ---
    ("Weather", "Forecasts & Current Weather", "Hourly/Daily Forecasts & Radar", "IMD Mausam Cyclone, Agromet & Nowcast Alerts", "https://mausam.imd.gov.in/", "3-hourly Indian district nowcasts, thunderstorm/cyclone tracks, and farmer agromet advisories", "No", "Yes", "Yes"),
    ("Environment", "Earth, Water & Disasters", "Hydrology, Seismic & Marine Data", "Central Water Commission (CWC) India Flood & Reservoir API", "https://ffs.india-water.gov.in/", "Real-time Indian river water levels, flood forecasts, and major reservoir live storage data", "No", "Yes", "Yes"),
    ("Environment", "Earth, Water & Disasters", "Hydrology, Seismic & Marine Data", "NCS (National Center for Seismology) India Earthquake API", "https://seismo.gov.in/", "Real-time earthquake epicenter, magnitude, and depth alerts across the Indian subcontinent", "No", "Yes", "Yes"),
    ("Environment", "Biodiversity & Ecology", "Flora, Fauna & Conservation", "Forest Survey of India (FSI) Fire Alerts & Forest Cover", "https://fsi.nic.in/", "Near real-time MODIS/SNPP satellite forest fire alerts across Indian states and districts", "No", "Yes", "Yes"),

    # --- FOOD & DRINK, SHOPPING, TRACKING, JOBS, NEWS, EDUCATION/BOOKS ---
    ("Food & Drink", "Nutrition & Food Databases", "Macro/Micronutrients & Barcodes", "Eat Right India & FSSAI Fortified Food Registry", "https://eatrightindia.gov.in/", "Indian fortified staples (+F), trans-fat free certification, and hygiene rating datasets", "No", "Yes", "Yes"),
    ("Shopping", "Product Identifiers", "UPC/EAN Barcode Lookups", "GS1 India DataKart Product & Barcode API", "https://www.gs1india.org/", "Verified Indian consumer product GTIN barcodes, MRP, net weight, and brand owner metadata", "apiKey", "Yes", "Yes"),
    ("Tracking", "Parcel & Courier Logistics", "Shipment Tracking & Delivery Status", "Delhivery, BlueDart & Ecom Express India Logistics API", "https://www.delhivery.com/developers", "Indian PIN-code serviceability, COD/prepaid freight rates, waybill generation & live tracking", "apiKey", "Yes", "Yes"),
    ("Jobs", "Tech & Startup Careers", "Software & Engineering Roles", "Naukri, Internshala & AICTE Internship Portal Feeds", "https://internship.aicte-india.org/", "Indian student internships, graduate engineering roles, and government skill apprenticeships", "No", "Yes", "Yes"),
    ("News", "Global Headlines & Journalism", "International News Aggregators", "All India Radio (Akashvani) & DD News Bulletin Feeds", "https://newsonair.gov.in/", "National and regional Indian audio/text news bulletins across 20+ Indian languages", "No", "Yes", "Yes"),
    ("Books", "Digital Libraries", "Public Domain Books & Archives", "National Digital Library of India (NDLI) IIT Kharagpur", "https://ndl.iitkgp.ac.in/", "Search millions of Indian textbooks, theses, manuscripts, and journals across Indian languages", "No", "Yes", "Yes"),
    ("Science & Math", "Space & Astronomy", "NASA, SpaceX, Satellites & Launches", "ISRO Missions, Satellites & Spacecraft Open Data", "https://www.isro.gov.in/", "ISRO launch vehicles (PSLV, LVM3), Chandrayaan/Aditya missions, and Indian satellite catalog", "No", "Yes", "Yes"),
    ("Art & Design", "Museums & Fine Art", "Digital Museum Collections", "National Museum New Delhi & Indian Culture Portal API", "https://indianculture.gov.in/", "Digitized Indian artifacts, miniature paintings, manuscripts, textiles, and heritage sites", "No", "Yes", "Yes"),
    ("Sports & Fitness", "Major League & Motorsports", "Cricket, NBA, NFL, F1 & Combat Sports", "Kabaddi (PKL), ISL Football & Indian Olympic Stats Feeds", "https://data.gov.in/", "Indian national sports federations, Khelo India medal tallies, and domestic league stats", "No", "Yes", "Yes"),
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis").fetchall()]

# 1. Re-route misclassified existing Indian entries into their proper sub-categories
for r in rows:
    name_low = r["name"].lower()
    if "ecourts" in name_low:
        r["sub_category"] = "Legislation & Parliamentary"
        r["sub_sub_category"] = "Judiciary & Court Records"
    elif "pincode" in name_low or "spatial india" in name_low or "lgd index" in name_low:
        r["sub_category"] = "Census & National Statistics"
        r["sub_sub_category"] = "Population & Socioeconomic Data"
    elif "mandi" in name_low or "msp" in name_low:
        r["sub_category"] = "National Open Data Portals"
        r["sub_sub_category"] = "Agriculture & Commodity Benchmarks"

# 2. Add all new Indian & domain-complete entries without duplicates
seen_keys = {(r["name"].lower(), r["url"].rstrip("/").lower()) for r in rows}
added = 0
for item in INDIA_DEEP_EXPANSION:
    key = (item[3].lower(), item[4].rstrip("/").lower())
    if key not in seen_keys:
        seen_keys.add(key)
        rows.append({
            "category": item[0],
            "sub_category": item[1],
            "sub_sub_category": item[2],
            "name": item[3],
            "url": item[4],
            "description": item[5],
            "auth": item[6],
            "https": item[7],
            "cors": item[8],
        })
        added += 1

conn.execute("DELETE FROM apis;")
conn.executemany(
    """INSERT INTO apis
       (category, sub_category, sub_sub_category, name, url, description, auth, https, cors)
       VALUES (:category, :sub_category, :sub_sub_category, :name, :url, :description, :auth, :https, :cors)""",
    rows,
)
conn.commit()
total_count = conn.execute("SELECT COUNT(*) FROM apis").fetchone()[0]
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Deep India Upgrade Complete: Added {added} new Indian APIs (Total DB: {total_count})")
