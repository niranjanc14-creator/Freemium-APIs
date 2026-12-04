import json
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

INDIA_AND_DOMAIN_COMPLETE_APIS = [
    # =========================================================================
    # 1. VEHICLE (Indian RC, DL, e-Challan, FASTag, Scrappage, EV Charging)
    # =========================================================================
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "Parivahan VAHAN 4.0 Vehicle RC API (API Setu)", "https://apisetu.gov.in/", "Verify Indian vehicle Registration Certificate (RC), chassis/engine details, fuel type, and fitness validity", "apiKey", "Yes", "Yes"),
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "Parivahan Sarathi Driving License API (API Setu)", "https://apisetu.gov.in/", "Verify Indian Driving License (DL) validity, vehicle classes, and RTO issuing authority", "apiKey", "Yes", "Yes"),
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "MoRTH e-Challan & Traffic Violation API", "https://echallan.parivahan.gov.in/", "Check pending traffic challans, offence history, and payment status by Indian vehicle number", "apiKey", "Yes", "Yes"),
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "NPCI NETC FASTag Toll & Wallet API", "https://www.npci.org.in/what-we-do/netc-fastag/product-overview", "Indian highway toll tag status, vehicle class mapping, and toll plaza transaction feeds", "apiKey", "Yes", "Yes"),
    ("Vehicle", "Automotive Specs & VIN Lookup", "Vehicle Decoding, Recalls & Trims", "VAHAN Homologation & Indian Make/Model Specs", "https://vahan.parivahan.gov.in/", "Official Indian OEM homologation data, ARAI mileage, GVW, and emission norms (BS-IV/BS-VI/EV)", "No", "Yes", "Yes"),
    ("Vehicle", "Automotive Specs & VIN Lookup", "Vehicle Decoding, Recalls & Trims", "OpenChargeMap India EV Charging Stations API", "https://openchargemap.org/site/develop/api", "Live EV charger locations, CCS2/Type-2 connectors, and kW ratings across Indian highways & cities", "apiKey", "Yes", "Yes"),

    # =========================================================================
    # 2. HEALTH (Indian ABDM, Ayushman, CoWIN, Jan Aushadhi, ICMR, e-Sanjeevani)
    # =========================================================================
    ("Health", "Healthcare Systems & EHR", "HL7 FHIR & Patient Records", "Ayushman Bharat Digital Mission (ABDM) Sandbox API", "https://sandbox.abdm.gov.in/", "India ABHA Health ID creation, consent manager, Health Information Exchange (HIE), and FHIR records", "OAuth", "Yes", "Yes"),
    ("Health", "Healthcare Systems & EHR", "Medical Terminology & Ontologies", "NRCeS SNOMED CT India & Drug Extension API", "https://www.nrces.in/standards/snomed-ct", "Indian clinical terminology standards, Ayurvedic/Unani/Siddha terms, and FHIR ValueSets", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "PMBJP Jan Aushadhi Generic Medicines Catalog", "https://janaushadhi.gov.in/", "Indian generic medicine compositions, MRP pricing, and Kendra store locator data", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Botanicals, Ayurveda & Dietary Supplements", "AYUSH Namaste Portal & Pharmacopoeia Datasets", "https://namstp.ayush.gov.in/", "Standardized Ayurveda, Siddha, and Unani morbidity codes and classical formulations", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Hospital & Surgical Facility Quality", "PM-JAY Empanelled Hospitals & Package Rates (NHA)", "https://pmjay.gov.in/", "Indian government health insurance empanelled hospitals, specialties, and surgical package codes", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Global Epidemiology & Outbreaks", "IDSP & MoHFW India Public Health Surveillance", "https://idsp.mohfw.gov.in/", "Indian state/district disease outbreak alerts, vector-borne surveillance, and health bulletins", "No", "Yes", "Yes"),
    ("Health", "Diagnostics & Lab Tests", "Laboratory Biomarkers & Panels", "ICMR & NABL Accredited Labs Directory API", "https://www.nabl-india.org/", "Search accredited diagnostic laboratories across Indian states and districts by test scope", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Endocrinology & Diabetes", "ICMR-INDIAB & National NCD Portal Indicators", "https://ncd.nhp.gov.in/", "Indian diabetes, hypertension, and non-communicable disease screening statistics", "No", "Yes", "Yes"),
    ("Health", "Nutrition & Preventive Wellness", "Food Composition & Micronutrients", "NIN Indian Food Composition Tables (IFCT) Dataset", "https://www.nin.res.in/", "Nutrient, glycemic, and micronutrient profiles of 500+ native Indian foods, millets, and spices", "No", "Yes", "Yes"),

    # =========================================================================
    # 3. AI & MACHINE LEARNING (Bhashini 22 Indic Languages, Sarvam AI, Krutrim, AI4Bharat)
    # =========================================================================
    ("AI & Machine Learning", "Speech, Audio & Vision", "ASR Transcription & Voice Synthesis", "BHASHINI ULCA API (22 Indian Languages)", "https://bhashini.gov.in/ulca", "MeitY National Language Translation Mission: ASR, TTS, OCR, and translation across 22 Indic languages", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Sarvam AI Indic LLM & Voice API", "https://docs.sarvam.ai/", "Indian sovereign AI models for Hindi, Telugu, Tamil, Kannada, Bengali, Marathi & code-mixed speech", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights Inference", "AI4Bharat Open Indic Models (IndicTrans2 / IndicWhisper)", "https://ai4bharat.iitm.ac.in/", "IIT Madras open-source Indic translation, speech recognition, and transliteration APIs", "No", "Yes", "Yes"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "MCP Registries & Tool Discovery", "API Setu OpenAPI & Agent Schema Gateway", "https://apisetu.gov.in/", "Machine-readable OpenAPI specs for 5,200+ Indian central & state government APIs", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Vector Databases & RAG", "Semantic Search & Embeddings", "Milvus / Zilliz Cloud Vector Search API", "https://milvus.io/docs/restful_api.md", "Distributed vector indexing and hybrid search for enterprise RAG applications", "apiKey", "Yes", "Yes"),

    # =========================================================================
    # 4. TRANSPORTATION (Indian Railways IRCTC/NTES, Metro GTFS, ULIP Logistics, Digiyatra)
    # =========================================================================
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "Indian Railways NTES / RailRadar Live Train API", "https://enquiry.indianrail.gov.in/", "Live train running status, PNR status, seat availability, and station schedules across India", "apiKey", "Yes", "Yes"),
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "Open Transit Data Delhi & Indian Metro GTFS", "https://otd.delhi.gov.in/", "Real-time GPS bus feeds, Delhi/Bengaluru/Hyderabad Metro routes, and GTFS schedules", "apiKey", "Yes", "Yes"),
    ("Transportation", "Routing & Traffic", "Turn-by-Turn & Road Conditions", "Mappls (MapmyIndia) Maps, Routing & Geocoding API", "https://apis.mappls.com/", "Hyper-local Indian turn-by-turn navigation, eLoc 6-char digital addresses, and live traffic", "OAuth", "Yes", "Yes"),
    ("Transportation", "Mobility & Transport Data", "Vehicles & Fleet APIs", "ULIP (Unified Logistics Interface Platform) India", "https://www.goulip.in/", "Govt of India unified gateway integrating VAHAN, Sarathi, FASTag, ICEGATE customs, and FOIS rail freight", "OAuth", "Yes", "Yes"),
    ("Transportation", "Aviation & Flight Tracking", "Live ADS-B, Airports & Schedules", "AAI & DGCA Indian Airport & Flight Status Feeds", "https://www.aai.aero/", "Indian domestic/international airport status, DigiYatra terminals, and aviation statistics", "No", "Yes", "Yes"),

    # =========================================================================
    # 5. WEATHER (IMD India Meteorological Dept, Mausam, Agromet, Skymet, Cyclone)
    # =========================================================================
    ("Weather", "Forecasts & Current Weather", "Hourly/Daily Forecasts & Radar", "IMD (India Meteorological Department) City & District API", "https://mausam.imd.gov.in/", "Official Indian 7-day district forecasts, monsoon onset, heatwave warnings, and Doppler radar", "No", "Yes", "Yes"),
    ("Weather", "Air Quality, UV & Pollen", "Atmospheric & Environmental Alerts", "CPCB National Air Quality Index (AQI) India API", "https://airquality.cpcb.gov.in/", "Real-time PM2.5, PM10, NO2, SO2, and AQI across 500+ Indian monitoring stations", "apiKey", "Yes", "Yes"),
    ("Weather", "Climate & Historical Weather", "Long-Term Meteorological Records", "IITM Pune & IMD Gridded Monsoon Rainfall Data", "https://www.tropmet.res.in/", "Historical Indian summer monsoon rainfall, drought indices, and agro-climatic zone data", "No", "Yes", "Yes"),

    # =========================================================================
    # 6. FOOD & DRINK (FSSAI License, Agmarknet Mandi Prices, ONDC Food, Zomato/Swiggy Open)
    # =========================================================================
    ("Food & Drink", "Nutrition & Food Databases", "Macro/Micronutrients & Barcodes", "FSSAI FoSCoS Food Business License Verification API", "https://foscos.fssai.gov.in/", "Verify 14-digit Indian FSSAI registration/license numbers, food categories, and validity", "apiKey", "Yes", "Yes"),
    ("Food & Drink", "Culinary & Restaurant Data", "Food Trivia & Menus", "ONDC Open Network Food & Grocery Catalog Protocol", "https://ondc.org/", "Beckn-protocol open APIs for Indian hyperlocal restaurant menus, grocery, and F&B discovery", "OAuth", "Yes", "Yes"),
    ("Food & Drink", "Recipes & Meal Planning", "Culinary Recipes & Ingredients", "Indian Regional Cuisine & Spice Pairing Dataset API", "https://cosylab.iiitd.edu.in/recipedb/", "IIIT-Delhi RecipeDB: 118,000+ global & Indian recipes broken down by ingredients, spices & nutrition", "No", "Yes", "Yes"),
    ("Food & Drink", "Beverages & Mixology", "Cocktails, Craft Beer, Wine & Coffee", "Coffee Board & Tea Board of India Auction & Origin Data", "https://www.indiacoffee.org/", "Indian Arabica/Robusta estates, Darjeeling/Assam tea auction prices, and GI-tag grades", "No", "Yes", "Yes"),

    # =========================================================================
    # 7. NEWS (Indian National/Regional News, PIB Govt Releases, All India Radio)
    # =========================================================================
    ("News", "Global Headlines & Journalism", "International News Aggregators", "NewsData.io India & Regional Languages API", "https://newsdata.io/documentation", "Live Indian headlines in English, Telugu, Hindi, Tamil, Kannada, Malayalam & Bengali", "apiKey", "Yes", "Yes"),
    ("News", "Regional & Topic Feeds", "Articles, RSS & Press Monitoring", "PIB (Press Information Bureau) Govt of India Feeds", "https://pib.gov.in/", "Official Government of India ministry press releases, cabinet decisions, and policy updates", "No", "Yes", "Yes"),
    ("News", "Tech & Startup News", "Developer & Technology Feeds", "YourStory, Inc42 & Indian Startup Ecosystem RSS/JSON", "https://inc42.com/feed/", "Indian startup funding rounds, fintech regulations, unicorns, and tech policy news", "No", "Yes", "Yes"),

    # =========================================================================
    # 8. JOBS (NCS National Career Service, UPSC/SSC Govt Jobs, Indian Startup/IT Jobs)
    # =========================================================================
    ("Jobs", "Global Job Aggregators", "Search & Recruitment Feeds", "National Career Service (NCS) India Portal API", "https://www.ncs.gov.in/", "Ministry of Labour & Employment verified job vacancies, skill centers, and career counseling", "apiKey", "Yes", "Yes"),
    ("Jobs", "Tech & Startup Careers", "Software & Engineering Roles", "Cutshort, Wellfound & Indian Tech Hiring Feeds", "https://wellfound.com/", "Engineering, AI, product, and startup roles across Bengaluru, Hyderabad, Pune, NCR & remote", "apiKey", "Yes", "Yes"),
    ("Jobs", "Remote & Distributed Work", "Remote Job Boards & Listings", "Adzuna India Jobs Search REST API", "https://developer.adzuna.com/", "Search Indian salary benchmarks, city-wise IT/non-IT job counts, and live job listings", "apiKey", "Yes", "Yes"),

    # =========================================================================
    # 9. FINANCE, CURRENCY, BANKING & BUSINESS (UPI, Razorpay IFSC, GST, MCA, RBI, NSE/BSE)
    # =========================================================================
    ("Finance", "Banking & Open Finance", "Account Aggregation & Bank Codes", "Razorpay IFSC & Indian Bank Branch Lookup API", "https://ifsc.razorpay.com/SBIN0000001", "Zero-auth REST lookup for any Indian bank IFSC code, MICR, branch address, UPI & NEFT/RTGS status", "No", "Yes", "Yes"),
    ("Finance", "Banking & Open Finance", "Account Aggregation & Bank Codes", "Sahamati Account Aggregator (AA) Framework API", "https://sahamati.org.in/", "RBI-regulated consent-based financial data sharing across Indian banks, mutual funds, and GST", "OAuth", "Yes", "Yes"),
    ("Finance", "Macroeconomics & Central Banks", "Global Economic Indicators", "RBI DBIE (Database on Indian Economy) Data Feeds", "https://data.rbi.org.in/", "Reserve Bank of India repo rates, forex reserves, CPI inflation, bank credit, and G-Sec yields", "No", "Yes", "Yes"),
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "BSE India Corporate Filings & Market Data API", "https://www.bseindia.com/", "BSE Sensex indices, corporate actions, quarterly results, and equity/debt listings", "No", "Yes", "Yes"),
    ("Currency Exchange", "Official & Spot FX Rates", "Central Bank & Interbank Rates", "FBIL / RBI Reference Exchange Rate API (INR)", "https://www.fbil.org.in/", "Official Financial Benchmarks India (FBIL) daily INR reference rates vs USD, EUR, GBP & JPY", "No", "Yes", "Yes"),
    ("Business", "Corporate Registries", "Company Filings & Tax IDs", "GSTN / GSTIN Taxpayer Search & E-Invoice API", "https://einvoice1.gst.gov.in/", "Verify Indian 15-digit GSTIN status, legal name, state jurisdiction, and e-Invoice IRN", "apiKey", "Yes", "Yes"),
    ("Business", "Corporate Registries", "Company Filings & Tax IDs", "MCA21 Indian Company & LLP Master Data (API Setu)", "https://apisetu.gov.in/", "Verify CIN/LLPIN, directors, registered office, paid-up capital, and RoC compliance status", "apiKey", "Yes", "Yes"),
    ("Data Validation", "Financial & Address Validation", "IBAN, VAT & Postal Verification", "DigiLocker & Aadhaar e-KYC / PAN Verification (API Setu)", "https://apisetu.gov.in/", "Consent-driven verification of Indian PAN, Aadhaar XML, Udyam MSME, and DigiLocker certificates", "OAuth", "Yes", "Yes"),

    # =========================================================================
    # 10. ENVIRONMENT & AGRICULTURE (e-NAM Mandi Prices, Agmarknet, Soil Health Card, Bhuvan)
    # =========================================================================
    ("Environment", "Agriculture & Soil Intelligence", "Crop Production & Commodity Stats", "Agmarknet & e-NAM Daily Mandi Commodity Prices API", "https://data.gov.in/apis", "Daily min/max/modal APMC mandi prices across India for maize, paddy, chillies, cotton & pulses", "apiKey", "Yes", "Yes"),
    ("Environment", "Agriculture & Soil Intelligence", "Agri-Weather & Soil Moisture", "Soil Health Card & ICAR Indian Soil Nutrients Portal", "https://soilhealth.dac.gov.in/", "District-level NPK, organic carbon, pH, and micronutrient fertility data across Indian states", "No", "Yes", "Yes"),
    ("Environment", "Earth, Water & Disasters", "Hydrology, Seismic & Marine Data", "INCOIS Indian Ocean & Coastal Advisory API", "https://incois.gov.in/", "Potential Fishing Zones (PFZ), tsunami alerts, ocean state forecasts & coastal water telemetry", "No", "Yes", "Yes"),
    ("Geocoding", "Spatial & Location Services", "Places & Coordinate Lookups", "ISRO Bhuvan Indian Geo-Platform & Satellite APIs", "https://bhuvan.nrsc.gov.in/", "ISRO satellite imagery, land-use/land-cover, watershed maps, and Indian administrative boundaries", "apiKey", "Yes", "Yes"),

    # =========================================================================
    # 11. IT, PROGRAMMING, SERVER, CLOUD, SECURITY, SOCIAL, SPORTS & ENTERTAINMENT
    # =========================================================================
    ("Development", "Network & Diagnostics", "Cloud, DNS & Edge Infrastructure", "NIXI & .IN Registry WHOIS / DNS Lookup API", "https://registry.in/", "Domain availability, registrar, and DNS records for .in, .co.in, .org.in & .gov.in domains", "No", "Yes", "Yes"),
    ("Development", "APIs & Developer Tooling", "Sandboxes, Search & SDK Helpers", "Postman Public API Network & Echo Sandbox", "https://postman-echo.com/get", "Test REST headers, auth, rate limits, and webhook payloads with zero setup", "No", "Yes", "Yes"),
    ("Programming", "Code Execution & Compilers", "Online Runtimes & Sandboxes", "Judge0 CE Open-Source Code Execution API", "https://ce.judge0.com/", "Compile and execute 60+ programming languages in isolated Docker sandboxes via REST", "No", "Yes", "Yes"),
    ("Programming", "Competitive Programming", "Contests, Ratings & Problem Sets", "Codeforces & LeetCode Public Contest APIs", "https://codeforces.com/apiHelp", "Live algorithm contest schedules, user ratings, problem tags, and submission stats", "No", "Yes", "Yes"),
    ("Security", "Vulnerabilities & Advisories", "CVE Databases & Package Audits", "CERT-In Indian Cyber Security Advisories Feed", "https://www.cert-in.org.in/", "Official Indian Computer Emergency Response Team vulnerability notes and threat alerts", "No", "Yes", "Yes"),
    ("Social", "Messaging & Community Chat", "Bots, Webhooks & Chat Platforms", "WhatsApp Business Cloud API (Meta)", "https://developers.facebook.com/docs/whatsapp/cloud-api", "Official REST API for WhatsApp templates, interactive flows, OTPs, and webhooks in India", "OAuth", "Yes", "Yes"),
    ("Phone", "Telecom & Messaging", "SMS & Voice Gateways", "TRAI DLT & MSG91 / Gupshup India SMS & OTP API", "https://docs.msg91.com/", "Indian DLT-compliant transactional SMS, voice OTP, and WhatsApp notifications", "apiKey", "Yes", "Yes"),
    ("Shopping", "E-Commerce & Marketplaces", "Product Catalogs, Pricing & Orders", "ONDC Retail & B2B Buyer/Seller Network API", "https://ondc.org/", "Open e-commerce protocol connecting Indian sellers, hyperlocal stores, and logistics providers", "OAuth", "Yes", "Yes"),
    ("Tracking", "Parcel & Courier Logistics", "Shipment Tracking & Delivery Status", "India Post Speed Post & Shiprocket Tracking API", "https://www.indiapost.gov.in/", "Track Speed Post, Registered Post, and multi-courier Indian shipments via AWB number", "apiKey", "Yes", "Yes"),
    ("Sports & Fitness", "Major League & Motorsports", "Cricket, NBA, NFL, F1 & Combat Sports", "CricAPI / CricketData Live IPL & ICC Scores API", "https://cricketdata.org/", "Live ball-by-ball IPL, T20, ODI, Test match scores, player stats, and series schedules", "apiKey", "Yes", "Yes"),
    ("Calendar", "Public & Religious Holidays", "Global & National Holiday Calendars", "Govt of India Gazetted & Restricted Holidays (data.gov.in)", "https://data.gov.in/", "Official Indian central/state public holidays, bank holidays, and festival dates", "apiKey", "Yes", "Yes"),
    ("Video", "Movies & TV Databases", "Cast, Ratings, Trailers & Episode Guides", "TMDB Multi-Language (Telugu, Hindi, Tamil, Malayalam) API", "https://developer.themoviedb.org/docs", "Indian regional & Bollywood movie metadata, cast, posters, trailers, and OTT providers", "apiKey", "Yes", "Yes"),
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis").fetchall()]
seen_keys = {(r["name"].lower(), r["url"].rstrip("/").lower()) for r in rows}

added = 0
for item in INDIA_AND_DOMAIN_COMPLETE_APIS:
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

india_count = conn.execute(
    "SELECT COUNT(*) FROM apis WHERE name LIKE '%India%' OR description LIKE '%India%' OR name LIKE '%VAHAN%' OR name LIKE '%BHASHINI%' OR name LIKE '%ABDM%' OR name LIKE '%IMD%' OR name LIKE '%FSSAI%' OR name LIKE '%ONDC%' OR name LIKE '%UPI%' OR name LIKE '%RBI%'"
).fetchone()[0]
total_count = conn.execute("SELECT COUNT(*) FROM apis").fetchone()[0]
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"India + Complete Domain Upgrade Done:")
print(f"  - Added {added} new Indian & domain-complete APIs")
print(f"  - Total APIs in Database: {total_count}")
print(f"  - Dedicated Indian APIs across categories: {india_count}")
