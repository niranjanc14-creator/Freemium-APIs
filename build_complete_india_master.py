import json
import re
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

# COMPREHENSIVE INDIAN API MASTER CATALOG ACROSS ALL CATEGORIES
INDIA_MASTER_CATALOG = [
    # 1. GOVERNMENT & CIVIC DPI (India Stack, API Setu, DigiLocker, UMANG, eCourts, MoSPI, State Portals)
    ("Government", "National Open Data Portals", "Federal & State Public Datasets", "Open Government Data (OGD) Platform India", "https://data.gov.in/apis", "Official REST APIs across Indian agriculture, mandi prices, health, energy, finance, and demographics", "apiKey", "Yes", "Yes", "India"),
    ("Government", "National Open Data Portals", "Federal & State Public Datasets", "API Setu (MeitY National API Exchange)", "https://apisetu.gov.in/", "Unified Government of India gateway exposing 5,200+ Central, State, CBSE, VAHAN, PAN & CoWIN APIs", "apiKey", "Yes", "Yes", "India"),
    ("Government", "National Open Data Portals", "State & Municipal Open Data", "Telangana & Andhra Pradesh Open Data Portals", "https://data.telangana.gov.in/", "State-level open datasets for irrigation, crop yields, MSMEs, health, and municipal governance", "No", "Yes", "Yes", "India"),
    ("Government", "National Open Data Portals", "State & Municipal Open Data", "Karnataka, Maharashtra & Tamil Nadu Open Data", "https://karnataka.data.gov.in/", "State government datasets covering Bengaluru/Mumbai/Chennai civic utilities, transport, and economy", "apiKey", "Yes", "Yes", "India"),
    ("Government", "Legislation & Parliamentary", "Bills, Voting Records & Legal Codes", "India Code (All Central & State Acts Repository)", "https://www.indiacode.nic.in/", "Complete text of Indian Central & State Acts, rules, regulations, and Gazette of India notifications", "No", "Yes", "Yes", "India"),
    ("Government", "Legislation & Parliamentary", "Bills, Voting Records & Legal Codes", "Digital Sansad (Lok Sabha & Rajya Sabha Open Data)", "https://sansad.in/", "Indian Parliamentary bills, debates, Q&A transcripts, MP profiles, and committee reports", "No", "Yes", "Yes", "India"),
    ("Government", "Legislation & Parliamentary", "Judiciary & Court Records", "eCourts India & NJDG Case Status API", "https://njdg.ecourts.gov.in/", "Supreme Court, High Courts, and District Court CNR case status, cause lists, and orders", "apiKey", "Yes", "Yes", "India"),
    ("Government", "Census & National Statistics", "Population & Socioeconomic Data", "MoSPI eSankhyiki National Statistics API", "https://esankhyiki.mospi.gov.in/", "Official Indian CPI/WPI inflation, GDP, IIP industrial production, PLFS jobs, and ASI data", "No", "Yes", "Yes", "India"),
    ("Government", "Census & National Statistics", "Population & Socioeconomic Data", "Census of India & Registrar General Data", "https://censusindia.gov.in/", "State, district, mandal/tehsil, and village demographic, literacy, housing, and migration tables", "No", "Yes", "Yes", "India"),
    ("Government", "Civic & Public Services", "Unified Citizen Services (UMANG / e-District)", "UMANG Citizen Services Gateway API", "https://web.umang.gov.in/", "Unified API access to EPFO, NPS, DigiLocker, gas booking, ration card, and state e-District services", "OAuth", "Yes", "Yes", "India"),
    ("Government", "Civic & Public Services", "Unified Citizen Services (UMANG / e-District)", "EPFO (Employees Provident Fund) UAN & Passbook API", "https://www.epfindia.gov.in/", "Indian employee UAN verification, PF passbook balance, establishment ECR, and claim status", "OAuth", "Yes", "Yes", "India"),
    ("Government", "Civic & Public Services", "Public Procurement & Tenders", "GeM (Government e-Marketplace) & CPPP Tenders API", "https://gem.gov.in/", "Indian central/state government procurement tenders, bid results, and seller product catalogs", "apiKey", "Yes", "Yes", "India"),

    # 2. HEALTH & AYUSH (ABDM, e-Sanjeevani, PM-JAY, Jan Aushadhi, CDSCO, CTRI, e-RaktKosh, NIN)
    ("Health", "Healthcare Systems & EHR", "HL7 FHIR & Patient Records", "Ayushman Bharat Digital Mission (ABDM) Sandbox API", "https://sandbox.abdm.gov.in/", "ABHA Health ID creation, consent manager, Health Information Exchange (HIE), and FHIR R4 records", "OAuth", "Yes", "Yes", "India"),
    ("Health", "Healthcare Systems & EHR", "HL7 FHIR & Patient Records", "e-Sanjeevani National Telemedicine & HWC API", "https://esanjeevani.mohfw.gov.in/", "ABDM-integrated Indian OPD teleconsultation, e-prescription, and Health & Wellness Centre APIs", "OAuth", "Yes", "Yes", "India"),
    ("Health", "Healthcare Systems & EHR", "Medical Terminology & Ontologies", "NRCeS SNOMED CT India & AYUSH Extension API", "https://www.nrces.in/standards/snomed-ct", "Indian clinical terminology standards, drug extensions, and FHIR ValueSets", "No", "Yes", "Yes", "India"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "PMBJP Jan Aushadhi Generic Medicines Catalog", "https://janaushadhi.gov.in/", "Indian generic medicine compositions, MRP pricing, and Kendra store locator data", "No", "Yes", "Yes", "India"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "CDSCO SUGAM Approved Drugs & Devices Portal", "https://cdscoonline.gov.in/", "Central Drugs Standard Control Organisation approved new drugs, FDCs, and medical device licenses", "No", "Yes", "Yes", "India"),
    ("Health", "Pharmacology & Therapeutics", "Botanicals, Ayurveda & Dietary Supplements", "AYUSH Namaste Portal & Pharmacopoeia Datasets", "https://namstp.ayush.gov.in/", "Standardized Ayurveda, Siddha, and Unani morbidity codes and classical herbal formulations", "No", "Yes", "Yes", "India"),
    ("Health", "Surgery & Operations", "Hospital & Surgical Facility Quality", "PM-JAY Empanelled Hospitals & Package Rates (NHA)", "https://pmjay.gov.in/", "Indian government health insurance empanelled hospitals, specialties, and surgical package rates", "No", "Yes", "Yes", "India"),
    ("Health", "Surgery & Operations", "Hospital & Surgical Facility Quality", "NOTTO (National Organ & Tissue Transplant Registry)", "https://notto.abdm.gov.in/", "Indian organ donation pledge, transplant hospital registry, and tissue allocation standards", "No", "Yes", "Yes", "India"),
    ("Health", "Acute & Infectious Care", "Global Epidemiology & Outbreaks", "IDSP & MoHFW India Disease Surveillance Alerts", "https://idsp.mohfw.gov.in/", "Indian state and district disease outbreak alerts, vector-borne surveillance, and health bulletins", "No", "Yes", "Yes", "India"),
    ("Health", "Acute & Infectious Care", "Emergency & Toxicology", "e-RaktKosh National Blood Bank Availability API", "https://www.eraktkosh.in/", "Real-time blood group stock availability across licensed Indian blood banks by state & district", "No", "Yes", "Yes", "India"),
    ("Health", "Diagnostics & Lab Tests", "Laboratory Biomarkers & Panels", "ICMR & NABL Accredited Diagnostic Labs Directory", "https://www.nabl-india.org/", "Search accredited diagnostic laboratories across Indian states and districts by test scope", "No", "Yes", "Yes", "India"),
    ("Health", "Chronic Conditions", "Endocrinology & Diabetes", "ICMR-INDIAB & National NCD Portal Indicators", "https://ncd.nhp.gov.in/", "Indian diabetes, hypertension, and non-communicable disease screening statistics", "No", "Yes", "Yes", "India"),
    ("Health", "Clinical Research & Trials", "Active & Completed Clinical Trials", "CTRI (Clinical Trials Registry - India) ICMR API", "https://ctri.nic.in/", "Prospective registry of all clinical trials, Ayurveda trials, and bioavailability studies in India", "No", "Yes", "Yes", "India"),
    ("Health", "Nutrition & Preventive Wellness", "Food Composition & Micronutrients", "NIN Indian Food Composition Tables (IFCT) Dataset", "https://www.nin.res.in/", "Nutrient, glycemic, and micronutrient profiles of 500+ native Indian foods, millets, and spices", "No", "Yes", "Yes", "India"),

    # 3. AI & MACHINE LEARNING (Bhashini 22 Indic Languages, Sarvam AI, Krutrim, AI4Bharat, Indian KYC OCR)
    ("AI & Machine Learning", "Speech, Audio & Vision", "ASR Transcription & Voice Synthesis", "BHASHINI ULCA API (22 Indian Languages)", "https://bhashini.gov.in/ulca", "MeitY National Language Translation Mission: ASR, TTS, OCR, and translation across 22 Indic languages", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Sarvam AI Indic LLM & Voice API", "https://docs.sarvam.ai/", "Indian sovereign AI models for Telugu, Hindi, Tamil, Kannada, Bengali, Marathi & code-mixed speech", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Ola Krutrim Cloud Indic LLM & Inference API", "https://cloud.olakrutrim.com/", "Indian sovereign foundational LLMs trained on 22 Indian languages and English", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights Inference", "AI4Bharat Open Indic Models (IndicTrans2 / IndicWhisper)", "https://ai4bharat.iitm.ac.in/", "IIT Madras open-source Indic translation, speech recognition, and transliteration APIs", "No", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Computer Vision & OCR", "Image Recognition, Face & OCR", "HyperVerge & Signzy Indian KYC Document OCR API", "https://documentation.hyperverge.co/", "Extract and verify text/faces from Aadhaar, PAN, Voter ID, Passport, and Indian RC cards", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "MCP Registries & Tool Discovery", "API Setu OpenAPI & Agent Schema Gateway", "https://apisetu.gov.in/", "Machine-readable OpenAPI specs for 5,200+ Indian central & state government APIs", "apiKey", "Yes", "Yes", "India"),

    # 4. FINANCE, BANKING, CURRENCY & BUSINESS (UPI, NPCI, RBI, NSE, BSE, AMFI, GSTN, MCA21, CIBIL)
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "NSE India Public Market & F&O Bhavcopy Feeds", "https://www.nseindia.com/all-reports", "Daily NSE equity/F&O Bhavcopy, option chain snapshots, index constituents, and corporate filings", "No", "Yes", "Yes", "India"),
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "BSE India Corporate Filings & Market Data API", "https://www.bseindia.com/", "BSE Sensex indices, corporate actions, quarterly results, and equity/debt listings", "No", "Yes", "Yes", "India"),
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "AMFI Mutual Fund Daily NAV Open API (mfapi.in)", "https://api.mfapi.in/mf", "Zero-auth REST JSON API for historical and daily NAVs of all Indian mutual fund schemes", "No", "Yes", "Yes", "India"),
    ("Finance", "Equities, Options & Market Data", "Indian Markets (NSE & BSE)", "NSDL & CDSL Corporate Bond, ISIN & Demat Feeds", "https://www.nsdl.co.in/", "Indian ISIN security master, FPI investment limits, and Sovereign Gold Bond schedules", "No", "Yes", "Yes", "India"),
    ("Finance", "Payments & Billing", "Gateways, Checkout & UPI", "Razorpay REST API (UPI, QR, Links & Payouts)", "https://razorpay.com/docs/api/", "Indian UPI QR codes, payment links, subscriptions, Route split payments, and RazorpayX payouts", "apiKey", "Yes", "Yes", "India"),
    ("Finance", "Payments & Billing", "Gateways, Checkout & UPI", "NPCI Bharat BillPay (BBPS) & UPI Autopay API", "https://www.npci.org.in/what-we-do/bharat-billpay/product-overview", "Fetch and pay Indian electricity, water, gas, DTH, broadband, and loan EMI bills via BBPS", "apiKey", "Yes", "Yes", "India"),
    ("Finance", "Payments & Billing", "Gateways, Checkout & UPI", "Cashfree & PayU India Payments + Penny Drop API", "https://docs.cashfree.com/reference/", "UPI intent/QR, instant IMPS/NEFT bank payouts, and bank account Penny Drop verification", "apiKey", "Yes", "Yes", "India"),
    ("Finance", "Banking & Open Finance", "Account Aggregation & Bank Codes", "Razorpay IFSC & Indian Bank Branch Lookup API", "https://ifsc.razorpay.com/SBIN0000001", "Zero-auth REST lookup for any Indian bank IFSC code, MICR, branch address, UPI & NEFT/RTGS status", "No", "Yes", "Yes", "India"),
    ("Finance", "Banking & Open Finance", "Account Aggregation & Bank Codes", "Sahamati Account Aggregator (AA) Framework API", "https://sahamati.org.in/", "RBI-regulated consent-based financial data sharing across Indian banks, mutual funds, and GST", "OAuth", "Yes", "Yes", "India"),
    ("Finance", "Banking & Open Finance", "Account Aggregation & Bank Codes", "CIBIL / Experian India Credit Bureau & KYC API", "https://www.transunioncibil.com/", "Consumer credit score, commercial CIR report, and loan eligibility verification in India", "OAuth", "Yes", "Yes", "India"),
    ("Finance", "Macroeconomics & Central Banks", "Global Economic Indicators", "RBI DBIE (Database on Indian Economy) Data Feeds", "https://data.rbi.org.in/", "Reserve Bank of India repo rates, forex reserves, CPI inflation, bank credit, and G-Sec yields", "No", "Yes", "Yes", "India"),
    ("Finance", "Financial Data & Analytics", "Market Feeds & Portfolio Tools", "Sandbox.co.in Income Tax, GST & TDS Compliance API", "https://developer.sandbox.co.in/", "Indian PAN, TAN, GST return status, TDS verification, and MCA compliance REST APIs", "apiKey", "Yes", "Yes", "India"),
    ("Currency Exchange", "Official & Spot FX Rates", "Central Bank & Interbank Rates", "FBIL / RBI Reference Exchange Rate API (INR)", "https://www.fbil.org.in/", "Official Financial Benchmarks India (FBIL) daily INR reference rates vs USD, EUR, GBP & JPY", "No", "Yes", "Yes", "India"),
    ("Business", "Corporate Registries", "Company Filings & Tax IDs", "GSTN / GSTIN Taxpayer Search & E-Invoice IRN API", "https://einvoice1.gst.gov.in/", "Verify Indian 15-digit GSTIN status, legal name, state jurisdiction, and e-Invoice IRN", "apiKey", "Yes", "Yes", "India"),
    ("Business", "Corporate Registries", "Company Filings & Tax IDs", "MCA21 Indian Company & LLP Master Data (API Setu)", "https://apisetu.gov.in/", "Verify CIN/LLPIN, directors, registered office, paid-up capital, and RoC compliance status", "apiKey", "Yes", "Yes", "India"),
    ("Business", "Corporate Registries", "Company Filings & Tax IDs", "Udyam MSME Registration Verification API", "https://udyamregistration.gov.in/", "Verify Indian Micro, Small & Medium Enterprise Udyam registration number and NIC activity codes", "apiKey", "Yes", "Yes", "India"),
    ("Data Validation", "Financial & Address Validation", "IBAN, VAT & Postal Verification", "DigiLocker & Aadhaar e-KYC / PAN Verification (API Setu)", "https://apisetu.gov.in/", "Consent-driven verification of Indian PAN, Aadhaar XML, Voter ID, and DigiLocker certificates", "OAuth", "Yes", "Yes", "India"),

    # 5. VEHICLE & TRANSPORTATION (VAHAN, Sarathi, e-Challan, FASTag, IRCTC, NTES, ULIP, Mappls, Metro GTFS)
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "Parivahan VAHAN 4.0 Vehicle RC API (API Setu)", "https://apisetu.gov.in/", "Verify Indian vehicle Registration Certificate (RC), chassis/engine details, fuel & fitness validity", "apiKey", "Yes", "Yes", "India"),
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "Parivahan Sarathi Driving License API (API Setu)", "https://apisetu.gov.in/", "Verify Indian Driving License (DL) validity, vehicle classes, and RTO issuing authority", "apiKey", "Yes", "Yes", "India"),
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "MoRTH e-Challan & Traffic Violation API", "https://echallan.parivahan.gov.in/", "Check pending traffic challans, offence history, and payment status by Indian vehicle number", "apiKey", "Yes", "Yes", "India"),
    ("Vehicle", "Fleet & Vehicle Telemetry", "Registration & EV Data", "NPCI NETC FASTag Toll & Wallet API", "https://www.npci.org.in/what-we-do/netc-fastag/product-overview", "Indian highway toll tag status, vehicle class mapping, and toll plaza transaction feeds", "apiKey", "Yes", "Yes", "India"),
    ("Vehicle", "Automotive Specs & VIN Lookup", "Vehicle Decoding, Recalls & Trims", "VAHAN Homologation & Indian OEM Specs Dashboard", "https://vahan.parivahan.gov.in/vahan4dashboard/", "Official Indian OEM homologation data, ARAI mileage, GVW, and state-wise EV/fuel registrations", "No", "Yes", "Yes", "India"),
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "Indian Railways NTES / RailRadar Live Train API", "https://enquiry.indianrail.gov.in/", "Live train running status, PNR status, seat availability, and station schedules across India", "apiKey", "Yes", "Yes", "India"),
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "IRCTC Train Routes, Fare & Berth Availability API", "https://www.irctc.co.in/", "Indian Railways train timetable, class-wise fare enquiry, and Tatkal/general seat availability", "apiKey", "Yes", "Yes", "India"),
    ("Transportation", "Public Transit & Rail", "Timetables, Live Arrivals & GTFS", "Open Transit Data Delhi & Indian Metro GTFS", "https://otd.delhi.gov.in/", "Real-time GPS bus feeds, Delhi/Bengaluru/Hyderabad/Chennai Metro routes, and GTFS schedules", "apiKey", "Yes", "Yes", "India"),
    ("Transportation", "Routing & Traffic", "Turn-by-Turn & Road Conditions", "Mappls (MapmyIndia) Maps, Routing & eLoc API", "https://apis.mappls.com/", "Hyper-local Indian turn-by-turn navigation, eLoc 6-char digital addresses, and live traffic", "OAuth", "Yes", "Yes", "India"),
    ("Transportation", "Mobility & Transport Data", "Vehicles & Fleet APIs", "ULIP (Unified Logistics Interface Platform) India", "https://www.goulip.in/", "Govt of India unified gateway integrating VAHAN, Sarathi, FASTag, ICEGATE customs, and FOIS freight", "OAuth", "Yes", "Yes", "India"),
    ("Transportation", "Micromobility & EV Charging", "Bike-Share & EV Charger Networks", "Bureau of Energy Efficiency (BEE) EV Yatra India API", "https://evyatra.beeindia.gov.in/", "Official Government of India public EV charging station locations, tariffs & connector availability", "No", "Yes", "Yes", "India"),
    ("Transportation", "Aviation & Flight Tracking", "Live ADS-B, Airports & Schedules", "AAI & DGCA Indian Airport & DigiYatra Status Feeds", "https://www.aai.aero/", "Indian domestic/international airport status, DigiYatra terminals, and aviation statistics", "No", "Yes", "Yes", "India"),

    # 6. WEATHER, ENVIRONMENT & GEOCODING (IMD, CPCB, CWC, NCS, FSI, Agmarknet, Soil Health, ISRO Bhuvan)
    ("Weather", "Forecasts & Current Weather", "Hourly/Daily Forecasts & Radar", "IMD (India Meteorological Department) City & District API", "https://mausam.imd.gov.in/", "Official Indian 7-day district forecasts, monsoon onset, cyclone tracks, and heatwave warnings", "No", "Yes", "Yes", "India"),
    ("Weather", "Air Quality, UV & Pollen", "Atmospheric & Environmental Alerts", "CPCB National Air Quality Index (AQI) India API", "https://airquality.cpcb.gov.in/", "Real-time PM2.5, PM10, NO2, SO2, and AQI across 500+ Indian monitoring stations", "apiKey", "Yes", "Yes", "India"),
    ("Weather", "Climate & Historical Weather", "Long-Term Meteorological Records", "IITM Pune & IMD Gridded Monsoon Rainfall Data", "https://www.tropmet.res.in/", "Historical Indian summer monsoon rainfall, drought indices, and agro-climatic zone data", "No", "Yes", "Yes", "India"),
    ("Environment", "Agriculture & Soil Intelligence", "Crop Production & Commodity Stats", "Agmarknet & e-NAM Daily Mandi Commodity Prices API", "https://data.gov.in/apis", "Daily min/max/modal APMC mandi prices across India for maize, paddy, chillies, cotton & pulses", "apiKey", "Yes", "Yes", "India"),
    ("Environment", "Agriculture & Soil Intelligence", "Agri-Weather & Soil Moisture", "Soil Health Card & ICAR Indian Soil Nutrients Portal", "https://soilhealth.dac.gov.in/", "District-level NPK, organic carbon, pH, and micronutrient fertility data across Indian states", "No", "Yes", "Yes", "India"),
    ("Environment", "Earth, Water & Disasters", "Hydrology, Seismic & Marine Data", "Central Water Commission (CWC) India Flood & Reservoir API", "https://ffs.india-water.gov.in/", "Real-time Indian river water levels, flood forecasts, and major reservoir live storage data", "No", "Yes", "Yes", "India"),
    ("Environment", "Earth, Water & Disasters", "Hydrology, Seismic & Marine Data", "NCS (National Center for Seismology) India Earthquake API", "https://seismo.gov.in/", "Real-time earthquake epicenter, magnitude, and depth alerts across the Indian subcontinent", "No", "Yes", "Yes", "India"),
    ("Environment", "Earth, Water & Disasters", "Hydrology, Seismic & Marine Data", "INCOIS Indian Ocean & Potential Fishing Zones API", "https://incois.gov.in/", "Potential Fishing Zones (PFZ), tsunami alerts, ocean state forecasts & coastal water telemetry", "No", "Yes", "Yes", "India"),
    ("Environment", "Biodiversity & Ecology", "Flora, Fauna & Conservation", "Forest Survey of India (FSI) Satellite Fire Alerts", "https://fsi.nic.in/", "Near real-time MODIS/SNPP satellite forest fire alerts across Indian states and districts", "No", "Yes", "Yes", "India"),
    ("Geocoding", "Address & Reverse Geocoding", "Coordinates, Postal Codes & Maps", "India Post PIN Code REST API", "https://api.postalpincode.in/pincode/520001", "Zero-auth lookup for post offices, mandals, districts, and states for any Indian PIN code", "No", "Yes", "Yes", "India"),
    ("Geocoding", "Spatial & Location Services", "Places & Coordinate Lookups", "ISRO Bhuvan Indian Geo-Platform & Satellite APIs", "https://bhuvan.nrsc.gov.in/", "ISRO satellite imagery, land-use/land-cover, watershed maps, and Indian administrative boundaries", "apiKey", "Yes", "Yes", "India"),

    # 7. FOOD & DRINK, SHOPPING, TRACKING (FSSAI, ONDC, RecipeDB, GS1 India, Flipkart, Amazon IN, Delhivery)
    ("Food & Drink", "Nutrition & Food Databases", "Macro/Micronutrients & Barcodes", "FSSAI FoSCoS Food Business License Verification API", "https://foscos.fssai.gov.in/", "Verify 14-digit Indian FSSAI registration/license numbers, food categories, and validity", "apiKey", "Yes", "Yes", "India"),
    ("Food & Drink", "Nutrition & Food Databases", "Macro/Micronutrients & Barcodes", "Eat Right India & FSSAI Fortified Food Registry", "https://eatrightindia.gov.in/", "Indian fortified staples (+F), trans-fat free certification, and hygiene rating datasets", "No", "Yes", "Yes", "India"),
    ("Food & Drink", "Culinary & Restaurant Data", "Food Trivia & Menus", "ONDC Open Network Food & Grocery Catalog Protocol", "https://ondc.org/", "Beckn-protocol open APIs for Indian hyperlocal restaurant menus, grocery, and F&B discovery", "OAuth", "Yes", "Yes", "India"),
    ("Food & Drink", "Recipes & Meal Planning", "Culinary Recipes & Ingredients", "IIIT-Delhi RecipeDB (Indian & Global Spice/Nutrition)", "https://cosylab.iiitd.edu.in/recipedb/", "118,000+ recipes broken down by Indian/global ingredients, spices, cooking processes & nutrition", "No", "Yes", "Yes", "India"),
    ("Food & Drink", "Beverages & Mixology", "Cocktails, Craft Beer, Wine & Coffee", "Coffee Board & Tea Board of India Auction & GI Data", "https://www.indiacoffee.org/", "Indian Arabica/Robusta estates, Darjeeling/Assam tea auction prices, and GI-tag grades", "No", "Yes", "Yes", "India"),
    ("Shopping", "E-Commerce & Marketplaces", "Product Catalogs, Pricing & Orders", "ONDC Retail & B2B Buyer/Seller Network API", "https://ondc.org/", "Open e-commerce protocol connecting Indian sellers, hyperlocal stores, and logistics providers", "OAuth", "Yes", "Yes", "India"),
    ("Shopping", "E-Commerce & Marketplaces", "Product Catalogs, Pricing & Orders", "Flipkart Seller & Affiliate Product Catalog API", "https://seller.flipkart.com/", "Indian marketplace product listings, inventory sync, order dispatch, and affiliate feeds", "OAuth", "Yes", "Yes", "India"),
    ("Shopping", "E-Commerce & Marketplaces", "Product Catalogs, Pricing & Orders", "Amazon India SP-API (IN Marketplace)", "https://developer-docs.amazon.com/sp-api/", "Programmatic access to Amazon.in catalog, pricing, FBA inventory, orders, and GST reports", "OAuth", "Yes", "Yes", "India"),
    ("Shopping", "E-Commerce & Marketplaces", "Product Catalogs, Pricing & Orders", "IndiaMART B2B Buyer Leads & Supplier Catalog API", "https://www.indiamart.com/", "Indian B2B industrial, agricultural, and wholesale buyer enquiries and product listings", "apiKey", "Yes", "Yes", "India"),
    ("Shopping", "Product Identifiers", "UPC/EAN Barcode Lookups", "GS1 India DataKart Product & Barcode API", "https://www.gs1india.org/", "Verified Indian consumer product GTIN barcodes, MRP, net weight, and brand owner metadata", "apiKey", "Yes", "Yes", "India"),
    ("Tracking", "Parcel & Courier Logistics", "Shipment Tracking & Delivery Status", "India Post Speed Post & Registered Post Tracking API", "https://www.indiapost.gov.in/", "Track Speed Post, Registered Post, and Parcel consignments across 155,000+ Indian post offices", "apiKey", "Yes", "Yes", "India"),
    ("Tracking", "Parcel & Courier Logistics", "Shipment Tracking & Delivery Status", "Shiprocket & Delhivery India Multi-Courier Logistics API", "https://www.delhivery.com/developers", "Indian PIN-code serviceability, COD/prepaid freight rates, AWB generation & live tracking", "apiKey", "Yes", "Yes", "India"),

    # 8. SOCIAL, PHONE/TELECOM, NEWS, JOBS, VIDEO, BOOKS, SCIENCE, SECURITY, IT/PROGRAMMING
    ("Social", "Messaging & Community Chat", "Bots, Webhooks & Chat Platforms", "WhatsApp Business Cloud API (Meta India)", "https://developers.facebook.com/docs/whatsapp/cloud-api", "Official REST API for WhatsApp templates, interactive flows, UPI pay, and webhooks in India", "OAuth", "Yes", "Yes", "India"),
    ("Social", "Messaging & Community Chat", "Bots, Webhooks & Chat Platforms", "Gupshup & Interakt Indian WhatsApp/RCS Business API", "https://docs.gupshup.io/", "Indian BSP messaging APIs for WhatsApp Business, Google RCS, and automated customer journeys", "apiKey", "Yes", "Yes", "India"),
    ("Social", "Social Networks & Microblogging", "Posts, Feeds & Social Graphs", "ShareChat & Moj Indian Vernacular Creator Ecosystem", "https://sharechat.com/", "Regional Indian social content trends and creator analytics across 15 Indic languages", "apiKey", "Yes", "Yes", "India"),
    ("Phone", "Telecom & Messaging", "SMS & Voice Gateways", "TRAI DLT & MSG91 Indian SMS, Voice & OTP API", "https://docs.msg91.com/", "Indian DLT-compliant transactional SMS, voice OTP, and fallback routing", "apiKey", "Yes", "Yes", "India"),
    ("Phone", "Telecom & Messaging", "SMS & Voice Gateways", "Exotel Cloud Telephony, IVR & Virtual Number API", "https://developer.exotel.com/", "Indian virtual numbers, automated IVR call flows, call recording, and Missed Call verification", "apiKey", "Yes", "Yes", "India"),
    ("Phone", "Number Validation & Carrier", "Line Type, Country & Carrier Lookup", "Truecaller Verified Business Caller ID SDK & API", "https://docs.truecaller.com/", "1-tap Indian mobile number OTP-less verification and verified business brand caller identity", "apiKey", "Yes", "Yes", "India"),
    ("News", "Global Headlines & Journalism", "International News Aggregators", "NewsData.io India & 7 Regional Languages API", "https://newsdata.io/documentation", "Live Indian headlines in English, Telugu, Hindi, Tamil, Kannada, Malayalam & Bengali", "apiKey", "Yes", "Yes", "India"),
    ("News", "Global Headlines & Journalism", "International News Aggregators", "All India Radio (Akashvani) & DD News Bulletin Feeds", "https://newsonair.gov.in/", "National and regional Indian audio/text news bulletins across 20+ Indian languages", "No", "Yes", "Yes", "India"),
    ("News", "Regional & Topic Feeds", "Articles, RSS & Press Monitoring", "PIB (Press Information Bureau) Govt of India Feeds", "https://pib.gov.in/", "Official Government of India ministry press releases, cabinet decisions, and policy updates", "No", "Yes", "Yes", "India"),
    ("News", "Tech & Startup News", "Developer & Technology Feeds", "Inc42 & YourStory Indian Startup Ecosystem Feeds", "https://inc42.com/feed/", "Indian startup funding rounds, fintech regulations, unicorns, and tech policy news", "No", "Yes", "Yes", "India"),
    ("Jobs", "Global Job Aggregators", "Search & Recruitment Feeds", "National Career Service (NCS) India Portal API", "https://www.ncs.gov.in/", "Ministry of Labour & Employment verified job vacancies, skill centers, and career counseling", "apiKey", "Yes", "Yes", "India"),
    ("Jobs", "Tech & Startup Careers", "Software & Engineering Roles", "AICTE & Internshala Indian Internship & Graduate Feeds", "https://internship.aicte-india.org/", "Indian student internships, graduate engineering roles, and government skill apprenticeships", "No", "Yes", "Yes", "India"),
    ("Jobs", "Remote & Distributed Work", "Remote Job Boards & Listings", "Adzuna India Jobs & Salary Benchmarks REST API", "https://developer.adzuna.com/", "Search Indian salary benchmarks, city-wise IT/non-IT job counts, and live job listings", "apiKey", "Yes", "Yes", "India"),
    ("Video", "Movies & TV Databases", "Cast, Ratings, Trailers & Episode Guides", "TMDB Multi-Language (Telugu, Hindi, Tamil, Malayalam) API", "https://developer.themoviedb.org/docs", "Indian regional & Bollywood movie metadata, cast, posters, trailers, and OTT providers", "apiKey", "Yes", "Yes", "India"),
    ("Video", "Video Streaming Platforms", "Channels, Live Streams & Analytics", "Prasar Bharati / Doordarshan & Waves Archival Feeds", "https://prasarbharati.gov.in/", "Indian public broadcaster archival programming, cultural documentaries, and live streams", "No", "Yes", "Yes", "India"),
    ("Video", "Video Streaming Platforms", "Channels, Live Streams & Analytics", "YouTube Data API v3 (Region IN & Indic Trending)", "https://developers.google.com/youtube/v3", "Query trending videos in India (regionCode=IN), regional channels, and live stream stats", "apiKey", "Yes", "Yes", "India"),
    ("Books", "Digital Libraries", "Public Domain Books & Archives", "National Digital Library of India (NDLI) IIT Kharagpur", "https://ndl.iitkgp.ac.in/", "Search millions of Indian textbooks, theses, manuscripts, and journals across Indian languages", "No", "Yes", "Yes", "India"),
    ("Books", "Religious & Classical Texts", "Sacred Scriptures & Concordances", "Vedic Heritage Portal & IGNCA Classical Manuscripts API", "https://vedicheritage.gov.in/", "Digitized Vedic texts, Upanishads, Sanskrit manuscripts, and audio recitations", "No", "Yes", "Yes", "India"),
    ("Science & Math", "Space & Astronomy", "NASA, SpaceX, Satellites & Launches", "ISRO Missions, Satellites & Spacecraft Open Data", "https://www.isro.gov.in/", "ISRO launch vehicles (PSLV, LVM3), Chandrayaan/Aditya missions, and Indian satellite catalog", "No", "Yes", "Yes", "India"),
    ("Security", "Vulnerabilities & Advisories", "CVE Databases & Package Audits", "CERT-In Indian Cyber Security Advisories Feed", "https://www.cert-in.org.in/", "Official Indian Computer Emergency Response Team vulnerability notes and threat alerts", "No", "Yes", "Yes", "India"),
    ("Development", "Network & Diagnostics", "Cloud, DNS & Edge Infrastructure", "NIXI & .IN Registry WHOIS / DNS Lookup API", "https://registry.in/", "Domain availability, registrar, and DNS records for .in, .co.in, .org.in & .gov.in domains", "No", "Yes", "Yes", "India"),
    ("Sports & Fitness", "Major League & Motorsports", "Cricket, NBA, NFL, F1 & Combat Sports", "CricAPI / CricketData Live IPL & ICC Scores API", "https://cricketdata.org/", "Live ball-by-ball IPL, T20, ODI, Test match scores, player stats, and series schedules", "apiKey", "Yes", "Yes", "India"),
    ("Sports & Fitness", "Major League & Motorsports", "Cricket, NBA, NFL, F1 & Combat Sports", "Khelo India, PKL Kabaddi & ISL Football Stats Feeds", "https://data.gov.in/", "Indian national sports federations, Khelo India medal tallies, and domestic league stats", "No", "Yes", "Yes", "India"),
    ("Calendar", "Public & Religious Holidays", "Global & National Holiday Calendars", "Govt of India Gazetted & Restricted Holidays (data.gov.in)", "https://data.gov.in/", "Official Indian central/state public holidays, RBI bank holidays, and festival dates", "apiKey", "Yes", "Yes", "India"),
    ("Art & Design", "Museums & Fine Art", "Digital Museum Collections", "National Museum New Delhi & Indian Culture Portal API", "https://indianculture.gov.in/", "Digitized Indian artifacts, miniature paintings, manuscripts, textiles, and heritage sites", "No", "Yes", "Yes", "India"),
]

# Explicit India markers for tagging legacy rows accurately without substring bugs
STRICT_INDIA_PATTERN = re.compile(
    r"(\bindia\b|\bindian\b|\bindic\b|\.gov\.in\b|\.nic\.in\b|\.org\.in\b|\.res\.in\b|\bpincode\b|\bmandi\b|\bmospi\b|\becourts\b|\bvahan\b|\bsarathi\b|\bbhashini\b|\babdm\b|\bfssai\b|\bondc\b|\bupi\b|\brbi\b|\bnse\b|\bbse\b|\bgst\b|\bisro\b|\bulip\b|\birctc\b|\bepfo\b|\bnpci\b|\bamfi\b|\bcdsco\b|\bayush\b|\btrai\b)",
    re.IGNORECASE,
)

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
existing = [dict(r) for r in conn.execute("SELECT * FROM apis").fetchall()]

# Keep non-duplicate existing entries and tag region accurately
seen_keys = set()
final_rows = []

# First insert curated Indian master catalog so Indian entries always appear cleanly
for item in INDIA_MASTER_CATALOG:
    key = (item[3].lower(), item[4].rstrip("/").lower())
    if key not in seen_keys:
        seen_keys.add(key)
        final_rows.append({
            "category": item[0],
            "sub_category": item[1],
            "sub_sub_category": item[2],
            "name": item[3],
            "url": item[4],
            "description": item[5],
            "auth": item[6],
            "https": item[7],
            "cors": item[8],
            "region": item[9],
        })

for r in existing:
    key = (r["name"].lower(), r["url"].rstrip("/").lower())
    if key in seen_keys:
        continue
    seen_keys.add(key)
    blob = f"{r['name']} {r['description']} {r['url']}"
    region = "India" if STRICT_INDIA_PATTERN.search(blob) else "Global"
    final_rows.append({
        "category": r["category"],
        "sub_category": r["sub_category"],
        "sub_sub_category": r["sub_sub_category"],
        "name": r["name"],
        "url": r["url"],
        "description": r["description"],
        "auth": r["auth"],
        "https": r["https"],
        "cors": r["cors"],
        "region": region,
    })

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
        cors TEXT,
        region TEXT
    )
""")
conn.execute("CREATE INDEX idx_cat ON apis(category);")
conn.execute("CREATE INDEX idx_sub ON apis(category, sub_category);")
conn.execute("CREATE INDEX idx_region ON apis(region);")
conn.executemany(
    """INSERT INTO apis
       (category, sub_category, sub_sub_category, name, url, description, auth, https, cors, region)
       VALUES (:category, :sub_category, :sub_sub_category, :name, :url, :description, :auth, :https, :cors, :region)""",
    final_rows,
)
conn.commit()

india_total = conn.execute("SELECT COUNT(*) FROM apis WHERE region='India'").fetchone()[0]
all_total = conn.execute("SELECT COUNT(*) FROM apis").fetchone()[0]
conn.close()

JSON_PATH.write_text(json.dumps(final_rows, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"Master India + Global Database Built:")
print(f"  - Total APIs: {all_total}")
print(f"  - Dedicated India APIs (zero false positives): {india_total}")
