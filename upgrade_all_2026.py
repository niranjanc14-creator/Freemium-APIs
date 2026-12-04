import json
import re
import sqlite3
from pathlib import Path

README_PATH = Path("README.md")
JSON_OUT = Path("apis.json")
DB_OUT = Path("apis.db")

# 1. COMPLETE 9-SUBCATEGORY HEALTH TAXONOMY (36+ curated clinical/organ/surgical/pharma APIs)
HEALTH_APIS = [
    ("Health", "Chronic Conditions", "Endocrinology & Diabetes", "OpenFDA Drug Adverse Events (Diabetes/Metabolic)", "https://open.fda.gov/apis/drug/event/", "Adverse event reports, insulin & oral hypoglycemic safety data", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Endocrinology & Diabetes", "NIH Clinical Tables - Conditions (ICD-10-CM)", "https://clinicaltables.nlm.nih.gov/apidoc/conditions/v3/doc.html", "Search chronic metabolic, thyroid, and diabetic ICD-10-CM codes", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Cardiology & Hypertension", "OpenFDA Device & Cardiovascular Recalls", "https://open.fda.gov/apis/device/recall/", "Cardiovascular stents, pacemakers, and blood pressure monitor data", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Oncology & Rare Diseases", "NCI Genomic Data Commons (GDC) API", "https://docs.gdc.cancer.gov/API/Users_Guide/Getting_Started/", "Cancer genomics, clinical trials, biospecimens, and tumor data", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Oncology & Rare Diseases", "MyVariant.info (Genetic & Chronic Disease Variants)", "https://myvariant.info/", "Aggregated human genetic variant annotations for chronic and rare diseases", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Autoimmune & Rheumatology", "Open Targets Platform GraphQL API", "https://platform-docs.opentargets.org/data-access/graphql-api", "Drug-target-disease associations for autoimmune, inflammatory, and chronic illnesses", "No", "Yes", "Yes"),
    ("Health", "Chronic Conditions", "Mental & Neurological Health", "NIMH / PubMed E-Utilities Neuroscience Search", "https://www.ncbi.nlm.nih.gov/books/NBK25501/", "Biomedical literature and clinical research on neurological and psychiatric conditions", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Global Epidemiology & Outbreaks", "WHO Global Health Observatory (GHO) OData API", "https://www.who.int/data/gho/info/gho-odata-api", "Global mortality, morbidity, infectious diseases, and health system indicators", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Global Epidemiology & Outbreaks", "CDC Open Data (Socrata API)", "https://data.cdc.gov/", "Public health surveillance datasets for influenza, vector-borne, and acute illnesses", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Tropical & Vector-Borne Diseases", "VEuPathDB (Eukaryotic Pathogen & Vector Genomics)", "https://veupathdb.org/veupathdb/app/static-content/content/VEuPathDB/webServices.html", "Malaria, dengue, leishmania, and vector-borne pathogen datasets", "No", "Yes", "Yes"),
    ("Health", "Acute & Infectious Care", "Emergency & Toxicology", "OpenFDA Drug Enforcement & Poisoning Reports", "https://open.fda.gov/apis/drug/enforcement/", "Acute drug recalls, contamination alerts, and safety warnings", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "3D Whole-Body & Organ Models", "Human Reference Atlas (HuBMAP) API", "https://humanatlas.io/api", "Anatomical structures, cell types, and biomarkers across all human organs", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "3D Whole-Body & Organ Models", "BioDigital Human API", "https://developer.biodigital.com/", "Interactive 3D human anatomy, organ systems, and disease visualizations", "apiKey", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Liver, Kidney & GI (Hepatology/Nephrology)", "Human Protein Atlas (Tissue & Organ Expression)", "https://www.proteinatlas.org/about/help/dataaccess", "Organ-specific protein and RNA expression across liver, kidney, gut, and heart", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Cardiopulmonary (Heart & Lungs)", "PhysioNet WFDB (ECG, EEG & Vital Signals)", "https://physionet.org/about/software/", "Open-access physiologic waveforms including ECG, blood pressure, and respiration", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Musculoskeletal & Orthopedics", "NIH Clinical Tables - Human Phenotype Ontology (HPO)", "https://clinicaltables.nlm.nih.gov/apidoc/hpo/v3/doc.html", "Standardized anatomical abnormalities across skeletal, muscular, and organ systems", "No", "Yes", "Yes"),
    ("Health", "Anatomy & Organ Systems", "Brain & Nervous System", "Allen Brain Atlas API", "https://help.brain-map.org/display/api/Allen+Brain+Atlas+API", "Neuroanatomy, brain structure ontologies, and gene expression maps", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Surgical & Procedural Coding", "NIH Clinical Tables - ICD-10-PCS Procedures", "https://clinicaltables.nlm.nih.gov/apidoc/icd10pcs/v3/doc.html", "Complete inpatient surgical operations and medical procedure codes", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Surgical & Procedural Coding", "NIH Clinical Tables - HCPCS & Outpatient Procedures", "https://clinicaltables.nlm.nih.gov/apidoc/hcpcs/v3/doc.html", "Outpatient procedures, surgical supplies, and medical equipment codes", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Medical Devices & Implants", "OpenFDA Unique Device Identification (UDI / GUDID)", "https://open.fda.gov/apis/device/udi/", "Surgical implants, orthopedic prosthetics, catheters, and OR device specs", "No", "Yes", "Yes"),
    ("Health", "Surgery & Operations", "Hospital & Surgical Facility Quality", "CMS Provider Data Catalog (Hospital Compare)", "https://data.cms.gov/provider-data/docs", "Hospital surgical complication rates, readmissions, and facility ratings", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "NLM RxNorm REST API", "https://lhncbc.nlm.nih.gov/RxNav/APIs/RxNormAPIs.html", "Normalized names, ingredients, strengths, and dosage forms for clinical drugs", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Prescription & OTC Drugs", "OpenFDA Drug Product Labeling (SPL)", "https://open.fda.gov/apis/drug/label/", "Full prescribing info, indications, contraindications, and dosage tables", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Drug Interactions & Contraindications", "DailyMed RESTful API (NLM)", "https://dailymed.nlm.nih.gov/dailymed/app-support-web-services.cfm", "Up-to-date FDA package inserts, active/inactive ingredients, and warnings", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Botanicals, Ayurveda & Dietary Supplements", "NIH Dietary Supplement Label Database (DSLD) API", "https://dsld.od.nih.gov/api-guide", "Ingredients, dosages, and label claims for vitamins, herbs, and nutraceuticals", "No", "Yes", "Yes"),
    ("Health", "Pharmacology & Therapeutics", "Botanicals, Ayurveda & Dietary Supplements", "ChEMBL REST API (Bioactive Molecules)", "https://www.ebi.ac.uk/chembl/api/data/docs", "Bioactivity, ADMET properties, and molecular targets of natural & synthetic compounds", "No", "Yes", "Yes"),
    ("Health", "Diagnostics & Lab Tests", "Laboratory Biomarkers & Panels", "NIH Clinical Tables - LOINC Lab Codes", "https://clinicaltables.nlm.nih.gov/apidoc/loinc_items/v3/doc.html", "Standardized codes for blood panels (HbA1c, LFT, lipid profile, CBC) and assays", "No", "Yes", "Yes"),
    ("Health", "Diagnostics & Lab Tests", "Medical Imaging (Radiology & Pathology)", "The Cancer Imaging Archive (TCIA) REST API", "https://wiki.cancerimagingarchive.net/display/Public/TCIA+Programmatic+Interface+REST+API+Guides", "De-identified DICOM CT, MRI, and PET scan datasets across organ systems", "No", "Yes", "Yes"),
    ("Health", "Diagnostics & Lab Tests", "Symptom & Triage Engines", "Infermedica Diagnostic Triage API", "https://developer.infermedica.com/docs/v3/", "AI symptom checker, differential diagnosis, and clinical triage interview engine", "apiKey", "Yes", "Yes"),
    ("Health", "Clinical Research & Trials", "Active & Completed Clinical Trials", "ClinicalTrials.gov REST API v2", "https://clinicaltrials.gov/data-api/api", "Search 490,000+ global interventional & observational trials, endpoints, and protocols", "No", "Yes", "Yes"),
    ("Health", "Clinical Research & Trials", "Biomedical Literature & Abstracts", "Europe PMC RESTful Web Service", "https://europepmc.org/RestfulWebService", "Full-text biomedical articles, clinical guidelines, and patent citations", "No", "Yes", "Yes"),
    ("Health", "Nutrition & Preventive Wellness", "Food Composition & Micronutrients", "USDA FoodData Central API", "https://fdc.nal.usda.gov/api-guide.html", "Detailed macro/micronutrient, amino acid, and polyphenol profiles for foods", "apiKey", "Yes", "Yes"),
    ("Health", "Nutrition & Preventive Wellness", "Packaged Foods & Allergens", "Open Food Facts REST API", "https://openfoodfacts.github.io/openfoodfacts-server/api/", "Barcode lookup, Nutri-Score, additives, and allergen data for global food products", "No", "Yes", "Yes"),
    ("Health", "Nutrition & Preventive Wellness", "Exercise, Rehab & Kinesiology", "Wger Workout & Exercise Manager API", "https://wger.de/en/software/api", "Muscle group mappings, rehabilitation exercises, and equipment database", "No", "Yes", "Yes"),
    ("Health", "Healthcare Systems & EHR", "HL7 FHIR & Patient Records", "HAPI FHIR Public Test Server", "https://hapi.fhir.org/baseR4/metadata", "Live HL7 FHIR R4 sandbox for Patient, Observation, Condition, and Procedure resources", "No", "Yes", "Yes"),
    ("Health", "Healthcare Systems & EHR", "Medical Terminology & Ontologies", "EBI Ontology Lookup Service (OLS4) API", "https://www.ebi.ac.uk/ols4/help", "Unified access to SNOMED, MONDO, UBERON anatomy, and Gene Ontology", "No", "Yes", "Yes"),
]

# 2. 2026 MODERN EXPANSION PACK ACROSS ALL CATEGORIES (AI/MCP, Agriculture, India/Global Gov, Finance, Cloud, DevOps, Security, etc.)
MODERN_2026_APIS = [
    # AI, LLMs & MCP Servers (2026 Ecosystem)
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Text, Reasoning & Multimodal APIs", "Google Gemini API", "https://ai.google.dev/gemini-api/docs", "Multimodal reasoning, long-context generation, audio/video understanding, and structured outputs", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Text, Reasoning & Multimodal APIs", "OpenRouter Unified LLM API", "https://openrouter.ai/docs", "Single OpenAI-compatible endpoint routing across 300+ open and frontier LLMs", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Inference & Open Weights", "Groq Cloud LPU Inference API", "https://console.groq.com/docs/quickstart", "Ultra-low latency inference for Llama, Mistral, Whisper, and Qwen models", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Inference & Open Weights", "Hugging Face Inference Providers API", "https://huggingface.co/docs/api-inference/index", "Serverless inference for 100,000+ open-source NLP, vision, and audio models", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Model Context Protocol (MCP) Registries", "Official MCP Registry API", "https://registry.modelcontextprotocol.io/", "Discover standardized Model Context Protocol servers and tool schemas for AI agents", "No", "Yes", "Yes"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Web Scraping & Agent Search", "Jina Reader & Search API", "https://jina.ai/reader/", "Convert any URL or search query into clean LLM-ready Markdown via simple prefix", "No", "Yes", "Yes"),
    ("AI & Machine Learning", "Vector Databases & Embeddings", "Semantic Search & RAG", "Qdrant Cloud & Open Source REST API", "https://qdrant.tech/documentation/interfaces/", "High-performance vector similarity search and payload filtering for RAG pipelines", "apiKey", "Yes", "Yes"),
    ("AI & Machine Learning", "Speech, Audio & Vision", "ASR & Text-to-Speech", "Deepgram Nova & Aura Voice API", "https://developers.deepgram.com/docs", "Real-time streaming speech-to-text transcription and low-latency voice synthesis", "apiKey", "Yes", "Yes"),

    # Agriculture, Aquaculture & Environment (2026)
    ("Environment", "Agriculture & Soil Intelligence", "Crop Production & Commodity Stats", "FAOSTAT Open Data API", "https://fenixservices.fao.org/faostat/api/v1/en/", "Global agricultural production, crop yields, fertilizer usage, and food trade balances", "No", "Yes", "Yes"),
    ("Environment", "Agriculture & Soil Intelligence", "Crop Production & Commodity Stats", "USDA NASS QuickStats API", "https://quickstats.nass.usda.gov/api", "Granular crop acreage, yield, livestock, and agricultural commodity prices", "apiKey", "Yes", "Yes"),
    ("Environment", "Agriculture & Soil Intelligence", "Agri-Weather & Soil Moisture", "Open-Meteo Soil & Evapotranspiration API", "https://open-meteo.com/en/docs", "Free hourly soil temperature, soil moisture by depth, solar radiation, and ET0 data", "No", "Yes", "Yes"),
    ("Environment", "Aquaculture & Marine Data", "Oceanography & Water Quality", "NOAA ERDDAP Environmental Data Server", "https://coastwatch.pfeg.noaa.gov/erddap/rest.html", "Sea surface temperature, dissolved oxygen, chlorophyll, and marine buoy feeds", "No", "Yes", "Yes"),
    ("Environment", "Biodiversity & Taxonomy", "Species & Ecology", "GBIF (Global Biodiversity Information Facility) API", "https://www.gbif.org/developer/summary", "Occurrence records, taxonomy, and ecological datasets for plants, fish, and wildlife", "No", "Yes", "Yes"),

    # Finance, Trading & Payments (2026)
    ("Finance", "Equities, Options & Market Data", "Real-Time & Historical Quotes", "Yahoo Finance Unofficial Query API (v8)", "https://query1.finance.yahoo.com/v8/finance/chart/AAPL", "OHLCV candlestick bars, splits, dividends, and intraday quotes for NSE, BSE, and US stocks", "No", "Yes", "Yes"),
    ("Finance", "Equities, Options & Market Data", "Fundamental & SEC Filings", "SEC EDGAR Company Facts JSON API", "https://data.sec.gov/api/xbrl/companyfacts/", "Official XBRL financial statements, balance sheets, and 10-K/10-Q filings with zero key", "No", "Yes", "Yes"),
    ("Finance", "Equities, Options & Market Data", "Multi-Asset Market Feeds", "Alpha Vantage & Twelve Data Free Tier", "https://twelvedata.com/docs", "Stocks, forex, ETFs, technical indicators, and WebSocket market streams", "apiKey", "Yes", "Yes"),
    ("Finance", "Macroeconomics & Central Banks", "Global Economic Indicators", "World Bank Open Data Indicators API v2", "https://datahelpdesk.worldbank.org/knowledgebase/articles/889392", "GDP, inflation, trade, agriculture, and macro indicators across 200+ countries", "No", "Yes", "Yes"),
    ("Finance", "Macroeconomics & Central Banks", "Global Economic Indicators", "FRED (Federal Reserve Economic Data) API", "https://fred.stlouisfed.org/docs/api/fred/", "800,000+ economic time series covering interest rates, CPI, commodities, and employment", "apiKey", "Yes", "Yes"),
    ("Finance", "Payments & Banking Infrastructure", "Payment Gateways & UPI/Cards", "Razorpay REST API", "https://razorpay.com/docs/api/", "Orders, UPI QR codes, payment links, subscriptions, and webhook verification", "apiKey", "Yes", "Yes"),
    ("Finance", "Payments & Banking Infrastructure", "Payment Gateways & UPI/Cards", "Stripe REST API", "https://docs.stripe.com/api", "Global payment intents, checkout sessions, billing, and Connect marketplace payouts", "apiKey", "Yes", "Yes"),

    # Cryptocurrency & Web3 (2026)
    ("Cryptocurrency", "Market Data & Aggregators", "Prices, Volume & Historical Charts", "CoinGecko Public API v3", "https://docs.coingecko.com/v3.0.1/reference/introduction", "Live prices, market cap, OHLC, and exchange volumes across 14,000+ crypto assets", "No", "Yes", "Yes"),
    ("Cryptocurrency", "DeFi & On-Chain Analytics", "TVL, Yields & Protocol Metrics", "DefiLlama Open API", "https://defillama.com/docs/api", "Total Value Locked (TVL), DEX volumes, stablecoin flows, and DeFi yields without API key", "No", "Yes", "Yes"),
    ("Cryptocurrency", "Blockchain RPC & Explorers", "Multi-Chain EVM & Solana Nodes", "LlamaRPC / PublicNode Free RPC Endpoints", "https://www.publicnode.com/", "Free JSON-RPC endpoints for Ethereum, Polygon, Base, Arbitrum, and Solana", "No", "Yes", "Yes"),

    # Government & Civic Open Data (2026)
    ("Government", "National Open Data Portals", "India Open Government Data", "Open Government Data (OGD) Platform India", "https://data.gov.in/apis", "Official datasets across Indian agriculture, mandi prices, health, energy, and demographics", "apiKey", "Yes", "Yes"),
    ("Government", "Postal, Civic & Geolocation", "Indian Postal & Geographic Codes", "India Post PIN Code REST API", "https://api.postalpincode.in/pincode/520001", "Lookup post offices, mandals, districts, and states for any Indian PIN code", "No", "Yes", "Yes"),
    ("Government", "Sanctions, Legal & Corporate Registries", "Global Corporate & Entity Identifiers", "GLEIF Legal Entity Identifier (LEI) API", "https://www.gleif.org/en/lei-data/gleif-api", "Verify global corporate entities, parent ownership, and registration status", "No", "Yes", "Yes"),

    # Development, Cloud & DevOps (2026)
    ("Development", "Source Control & CI/CD", "Repositories, Issues & Actions", "GitHub REST & GraphQL API", "https://docs.github.com/en/rest", "Automate repositories, pull requests, releases, issues, and GitHub Actions workflows", "OAuth", "Yes", "Yes"),
    ("Development", "Container Registries & Cloud", "Images, Packages & DNS", "Cloudflare REST API v4", "https://developers.cloudflare.com/api/", "Manage DNS records, Workers, KV storage, Tunnels, and WAF rules programmatically", "apiKey", "Yes", "Yes"),
    ("Development", "Code Execution & Sandboxes", "Online Compilers & Runtimes", "Piston Code Execution Engine API", "https://github.com/engineer-man/piston", "Execute untrusted code snippets across 50+ programming languages via REST", "No", "Yes", "Yes"),

    # Security & Threat Intelligence (2026)
    ("Security", "Vulnerabilities & Advisories", "CVEs & Software Supply Chain", "OSV.dev (Open Source Vulnerabilities) API", "https://google.github.io/osv.dev/api/", "Query security advisories across PyPI, npm, Go, Cargo, and Linux packages", "No", "Yes", "Yes"),
    ("Security", "Threat Intelligence & Reputation", "Malware, URL & IP Reputation", "Abuse.ch URLhaus & ThreatFox API", "https://urlhaus-api.abuse.ch/", "Real-time malicious URL, malware payload, and IOC threat intelligence feeds", "No", "Yes", "Yes"),

    # Transportation & Logistics (2026)
    ("Transportation", "Aviation & Live Flight Tracking", "ADS-B Aircraft Telemetry", "OpenSky Network REST API", "https://openskynetwork.github.io/opensky-api/", "Live global aircraft positions, altitude, velocity, and flight trajectories", "No", "Yes", "Yes"),
    ("Transportation", "Routing, Transit & Geocoding", "OpenStreetMap Routing Engine", "OSRM (Open Source Routing Machine) Demo API", "http://project-osrm.org/docs/v5.24.0/api/", "Turn-by-turn driving/walking routes, distance matrices, and trip optimization", "No", "Yes", "Yes"),

    # Weather (2026)
    ("Weather", "Global Forecasts & Radar", "High-Resolution Weather Models", "Open-Meteo Free Weather Forecast API", "https://open-meteo.com/en/docs", "16-day forecasts, historical weather, air quality, and marine waves with zero API key", "No", "Yes", "Yes"),
]

# 3. KEYWORD ROUTER TO CLASSIFY ALL 2,539 LEGACY APIS INTO SUB-CATEGORIES & SUB-SUB-CATEGORIES
SUB_RULES = {
    "Animals": [
        (r"cat|kitten", ("Companion Pets", "Felines & Cats")),
        (r"dog|puppy|shibe|fox", ("Companion Pets", "Canines & Foxes")),
        (r"bird|duck|owl", ("Wildlife & Avian", "Birds & Waterfowl")),
        (r"fish|shark|whale|marine|aquatic", ("Aquatic & Marine", "Marine & Freshwater Fauna")),
        (r".*", ("General Fauna & Trivia", "Animal Facts & Photos")),
    ],
    "Anime": [
        (r"manga|comic|read", ("Manga & Print", "Manga Databases & Readers")),
        (r"quote|gif|waifu|meme|image", ("Media & Quotes", "Character Art, GIFs & Quotes")),
        (r".*", ("Anime Catalogs & Tracking", "Series Metadata & Watchlists")),
    ],
    "Anti-Malware": [
        (r"phish|url|domain|link|safe", ("Web & URL Reputation", "Phishing & Malicious Link Scanners")),
        (r"hash|file|binary|virus|malware|sandbox", ("File & Binary Analysis", "Malware Hashes & Threat Feeds")),
        (r".*", ("Threat Intelligence", "IOCs & Security Reputation")),
    ],
    "Art & Design": [
        (r"museum|rijk|met |harvard|chicago|gallery|painting", ("Museums & Fine Art", "Digital Museum Collections")),
        (r"color|palette|gradient", ("Design Utilities", "Color Palettes & Harmonies")),
        (r"icon|font|emoji|svg|illustration", ("UI Assets & Typography", "Icons, Fonts & Vector Assets")),
        (r".*", ("Creative Inspiration", "Generative Art & Design Feeds")),
    ],
    "Authentication & Authorization": [
        (r"oauth|oidc|sso|saml|identity|login|auth0|okta", ("Identity Providers (IdP)", "OAuth2, OIDC & SSO")),
        (r"2fa|mfa|otp|totp|password|passkey|biometric", ("Multi-Factor & Credentials", "OTP, Passkeys & Password Security")),
        (r".*", ("Access Control & Tokens", "JWT & Session Management")),
    ],
    "Blockchain": [
        (r"ethereum|eth|etherscan|solidity|evm|polygon|bsc", ("EVM Ecosystems", "Ethereum & Layer-2 Explorers")),
        (r"bitcoin|btc|satoshi|lightning", ("Bitcoin Network", "BTC Blocks, Mempool & Lightning")),
        (r"ipfs|filecoin|arweave|nft|storage", ("Decentralized Storage & NFTs", "IPFS & Digital Collectibles")),
        (r".*", ("Multi-Chain Infrastructure", "Nodes, RPCs & Chain Indexers")),
    ],
    "Books": [
        (r"quran|bible|hadith|gita|vedic|scripture", ("Religious & Classical Texts", "Sacred Scriptures & Concordances")),
        (r"gutendex|gutenberg|open library|archive|ebook", ("Digital Libraries", "Public Domain Books & Archives")),
        (r".*", ("Bibliographic Metadata", "ISBN Lookup, Reviews & Catalogs")),
    ],
    "Business": [
        (r"company|corporate|lei|registration|vat|abn|opencorporates", ("Corporate Registries", "Company Filings & Tax IDs")),
        (r"crm|lead|marketing|email|campaign|mailchimp", ("CRM & Marketing", "Campaigns, Leads & Automation")),
        (r"invoice|accounting|erp|hr|payroll", ("Operations & ERP", "Invoicing, Accounting & HR")),
        (r".*", ("B2B Intelligence", "Business Directories & Analytics")),
    ],
    "Calendar": [
        (r"holiday|bank holiday|festival|observance", ("Public & Religious Holidays", "Global & National Holiday Calendars")),
        (r"name day|nameday|saint|lunar|hijri|hebrew", ("Cultural & Lunar Calendars", "Name Days & Alternative Calendars")),
        (r".*", ("Scheduling & Time", "Event Sync & Availability")),
    ],
    "Cloud Storage & File Sharing": [
        (r"drive|dropbox|box|onedrive|nextcloud", ("Consumer & Enterprise Cloud", "Cloud Drive Sync & Storage")),
        (r"upload|file|transfer|paste|bin|anon", ("Temporary & Direct Hosting", "File Drop & Ephemeral Sharing")),
        (r".*", ("Object & Media Storage", "Buckets & CDN File Delivery")),
    ],
    "Continuous Integration": [
        (r"github|gitlab|bitbucket|circleci|travis|jenkins|build", ("CI/CD Pipelines", "Build Automation & Workflows")),
        (r".*", ("Release & Quality Gates", "Test Runners & Deployment Hooks")),
    ],
    "Cryptocurrency": [
        (r"exchange|binance|coinbase|kraken|orderbook|trade", ("Exchanges & Trading", "Spot/Derivatives & Orderbooks")),
        (r"defi|dex|uniswap|tvl|yield|pool|swap", ("DeFi & On-Chain Analytics", "DEX Liquidity, TVL & Yields")),
        (r"wallet|address|explorer|gas|mempool", ("Wallets & On-Chain Tools", "Gas Trackers & Address Balances")),
        (r".*", ("Market Data & Aggregators", "Prices, Tickers & Market Cap")),
    ],
    "Currency Exchange": [
        (r"central bank|ecb|rbi|fed|fixer|exchangerate|frankfurter", ("Official & Spot FX Rates", "Central Bank & Interbank Rates")),
        (r".*", ("Multi-Currency Conversion", "Historical & Real-Time Forex")),
    ],
    "Data Validation": [
        (r"email|mx|disposable|mailbox", ("Email Verification", "Syntax, MX & Disposable Checks")),
        (r"phone|numverify|hlr|sms|carrier", ("Phone & Telecom Validation", "Number Formatting & Carrier Lookup")),
        (r"vat|iban|tax|postcode|zip|address", ("Financial & Address Validation", "IBAN, VAT & Postal Verification")),
        (r".*", ("General Input Sanitization", "Schema & Identity Validators")),
    ],
    "Development": [
        (r"github|gitlab|git|repo|npm|pypi|crate|maven|package", ("Code & Package Registries", "Git Hosting & Dependency Metadata")),
        (r"qr|barcode|screenshot|pdf|html|markdown|url|short", ("Document & Web Utilities", "QR Codes, Screenshots & Converters")),
        (r"ip|dns|whois|ssl|http|headers|ping|uptime", ("Network & Diagnostics", "IP, DNS, SSL & Uptime Monitors")),
        (r"uuid|hash|regex|cron|json|base64", ("Developer Primitives", "IDs, Encoders & Formatters")),
        (r".*", ("APIs & Developer Tooling", "Sandboxes, Testing & SDK Helpers")),
    ],
    "Dictionaries": [
        (r"urban|slang|rhyme|synonym|thesaurus|wordnet", ("Lexical & Slang", "Thesaurus, Rhymes & Slang")),
        (r"kanji|chinese|japanese|french|german|spanish|multilingual", ("Multilingual & Character Sets", "Foreign Language & Kanji Dictionaries")),
        (r".*", ("Definitions & Etymology", "Standard English & Word Definitions")),
    ],
    "Documents & Productivity": [
        (r"notion|trello|todo|task|jira|asana|kanban", ("Task & Project Management", "Boards, Issues & To-Do Lists")),
        (r"docs|sheets|pdf|office|markdown|note", ("Document Authoring", "Docs, Spreadsheets & Note-Taking")),
        (r".*", ("Workplace Productivity", "Workflow & Collaboration Tools")),
    ],
    "Email": [
        (r"temp|disposable|guerrilla|mailinator|10minute", ("Disposable Inboxes", "Temporary & Testing Email APIs")),
        (r"send|smtp|mailgun|sendgrid|postmark|resend", ("Transactional Email", "SMTP & Delivery APIs")),
        (r".*", ("Inbox & Mail Management", "IMAP/Webmail & Parsing")),
    ],
    "Entertainment": [
        (r"joke|meme|chuck|dad|humor|pun", ("Humor & Memes", "Jokes, Puns & Meme Generators")),
        (r"trivia|quiz|fact|riddle|bored|random", ("Trivia & Randomizers", "Quizzes, Facts & Activity Ideas")),
        (r".*", ("Pop Culture & Fun", "Novelty & Interactive Feeds")),
    ],
    "Environment": [
        (r"air|aqi|pollution|pm2|carbon|emission|co2", ("Air Quality & Carbon", "AQI, Emissions & Carbon Footprint")),
        (r"agri|soil|crop|farm|fao|usda", ("Agriculture & Soil Intelligence", "Crop Yields, Soil & Agri-Data")),
        (r"water|ocean|marine|tide|flood|river|quake|earthquake", ("Earth, Water & Disasters", "Hydrology, Seismic & Marine Data")),
        (r"species|plant|tree|gbif|biodiversity|forest", ("Biodiversity & Ecology", "Flora, Fauna & Conservation")),
        (r".*", ("Environmental Monitoring", "Sustainability & Climate Telemetry")),
    ],
    "Events": [
        (r"ticket|concert|seatgeek|ticketmaster|eventbrite", ("Live Tickets & Venues", "Concerts, Theater & Event Discovery")),
        (r"meetup|conference|hackathon|tech", ("Community & Tech Events", "Meetups, Talks & Hackathons")),
        (r".*", ("Event Listings", "Local & Global Event Schedules")),
    ],
    "Finance": [
        (r"stock|equity|nasdaq|nyse|nse|bse|sec|edgar|yahoo|alpha|twelve|finnhub|polygon", ("Equities, Options & Market Data", "Stock Quotes, OHLC & SEC Filings")),
        (r"bank|plaid|nordigen|open banking|iban|swift|bic", ("Banking & Open Finance", "Account Aggregation & Bank Codes")),
        (r"world bank|fred|imf|gdp|inflation|treasury|macro", ("Macroeconomics & Central Banks", "GDP, Rates & Economic Indicators")),
        (r"stripe|razorpay|paypal|payment|invoice|tax", ("Payments & Billing", "Gateways, Checkout & Tax APIs")),
        (r".*", ("Financial Data & Analytics", "Market Feeds & Portfolio Tools")),
    ],
    "Food & Drink": [
        (r"cocktail|beer|wine|whisky|drink|coffee|tea|brewery", ("Beverages & Mixology", "Cocktails, Craft Beer, Wine & Coffee")),
        (r"recipe|meal|cook|spoonacular|edamam|ingredient", ("Recipes & Meal Planning", "Culinary Recipes & Ingredients")),
        (r"nutrition|calorie|food facts|barcode|usda", ("Nutrition & Food Databases", "Macro/Micronutrients & Barcodes")),
        (r".*", ("Culinary & Restaurant Data", "Food Trivia & Menus")),
    ],
    "Games & Comics": [
        (r"pokemon|pokeapi|mtg|magic|yugioh|hearthstone|card", ("Trading Card & Monster Games", "Pokémon, MTG & Collectible Cards")),
        (r"steam|riot|league|dota|valorant|fortnite|minecraft|roblox|overwatch", ("Esports & PC/Console Games", "Player Stats, Matches & Storefronts")),
        (r"xkcd|marvel|comic|superhero|manga", ("Comics & Superheroes", "Webcomics, Marvel & Hero Lore")),
        (r"chess|lichess|board|dnd|dice|trivia", ("Board Games, Chess & Tabletop", "Chess Engines, D&D & Tabletop")),
        (r".*", ("Video Game Catalogs", "IGDB, RAWG & Game Metadata")),
    ],
    "Geocoding": [
        (r"ip|geoip|ipapi|ipinfo|maxmind", ("IP Geolocation", "IP-to-Location, ASN & Timezone")),
        (r"post|zip|pincode|address|nominatim|mapbox|openstreetmap|osm", ("Address & Reverse Geocoding", "Coordinates, Postal Codes & Maps")),
        (r"country|city|state|elevation|timezone", ("Geographic Boundaries & Elevation", "Countries, Cities & Terrain")),
        (r".*", ("Spatial & Location Services", "Places & Coordinate Lookups")),
    ],
    "Government": [
        (r"india|uk|usa|canada|australia|eu|data\.gov|open data", ("National Open Data Portals", "Federal & State Public Datasets")),
        (r"parliament|congress|senate|vote|legislation|law|court", ("Legislation & Parliamentary", "Bills, Voting Records & Legal Codes")),
        (r"census|demographics|statistics|eurostat", ("Census & National Statistics", "Population & Socioeconomic Data")),
        (r".*", ("Civic & Public Services", "Municipal & Regulatory Feeds")),
    ],
    "Health": [
        (r"covid|corona|pandemic|sars-cov", ("COVID-19 & Pandemic Trackers", "Legacy Pandemic Feeds")),
        (r".*", ("General Medical & Wellness", "Health Datasets")),
    ],
    "Jobs": [
        (r"remote|remotive|weworkremotely|nomad", ("Remote & Distributed Work", "Remote Job Boards & Listings")),
        (r"github|tech|developer|engineer|startup|ycombinator", ("Tech & Startup Careers", "Software & Engineering Roles")),
        (r".*", ("Global Job Aggregators", "Search & Recruitment Feeds")),
    ],
    "Machine Learning": [
        (r"vision|image|face|ocr|object|detect", ("Computer Vision & OCR", "Image Recognition, Face & OCR")),
        (r"nlp|text|sentiment|translate|language|huggingface", ("NLP & Text Analytics", "Sentiment, Entities & Language Models")),
        (r"speech|voice|audio|tts|stt|whisper", ("Speech & Audio AI", "Transcription & Voice Synthesis")),
        (r".*", ("ML Platforms & Datasets", "Model Hosting & Training Tools")),
    ],
    "Music": [
        (r"spotify|last\.fm|deezer|apple|soundcloud|itunes", ("Streaming & Scrobbling", "Playlists, Charts & Track Metadata")),
        (r"lyric|genius|musixmatch|chord|tab", ("Lyrics & Sheet Music", "Song Lyrics, Chords & Tabs")),
        (r"musicbrainz|discogs|band|artist|album", ("Music Encyclopedia & Discographies", "Artists, Releases & Audio Features")),
        (r".*", ("Audio & Radio Streams", "Internet Radio & Sound Samples")),
    ],
    "News": [
        (r"hacker news|tech|wired|verge|product hunt", ("Tech & Startup News", "Developer & Technology Feeds")),
        (r"guardian|nytimes|bbc|reuters|newsapi|gnews|bing", ("Global Headlines & Journalism", "International News Aggregators")),
        (r".*", ("Regional & Topic Feeds", "Articles, RSS & Press Monitoring")),
    ],
    "Open Data": [
        (r"wikipedia|wikidata|dbpedia|wikimedia", ("Knowledge Graphs & Encyclopedias", "Wikipedia, Wikidata & Linked Data")),
        (r"archive|wayback|dataset|kaggle|cern", ("Public Archives & Research Repos", "Web Archives & Open Datasets")),
        (r".*", ("Civic & Community Open Data", "Cross-Domain Public Feeds")),
    ],
    "Open Source Projects": [
        (r"github|gitlab|npm|pypi|libraries\.io|open collective", ("Ecosystem & Dependency Metrics", "Package Stats, Maintainers & Funding")),
        (r".*", ("OSS Project Directories", "Open Source Discovery & Badges")),
    ],
    "Patent": [
        (r"uspto|epo|google patents|wipo|patent", ("Patent Search & IP Filings", "Global Patent Databases & Citations")),
        (r".*", ("Intellectual Property", "Trademarks & Patent Analytics")),
    ],
    "Personality": [
        (r"quote|stoic|advice|affirmation|motivat|inspire", ("Quotes & Daily Wisdom", "Stoic, Motivational & Advice Feeds")),
        (r"horoscope|zodiac|astrology|tarot|numerology", ("Astrology & Divination", "Horoscopes, Zodiac & Tarot")),
        (r".*", ("Fun & Character Traits", "Name Predictions & Trivia")),
    ],
    "Phone": [
        (r"verify|validate|numverify|lookup|carrier|hlr", ("Number Validation & Carrier", "Line Type, Country & Carrier Lookup")),
        (r".*", ("Telecom & Messaging", "SMS & Voice Gateways")),
    ],
    "Photography": [
        (r"unsplash|pexels|pixabay|flickr|photo|wallpaper", ("Stock & High-Res Photography", "Royalty-Free Photo Libraries")),
        (r"lorem|picsum|placeholder|avatar", ("Placeholder & Avatar Images", "Dynamic Dummy & Profile Photos")),
        (r".*", ("Image Hosting & Galleries", "Curated Photography Feeds")),
    ],
    "Programming": [
        (r"compile|execute|judge0|piston|sandbox|repl", ("Code Execution & Compilers", "Online Runtimes & Sandboxes")),
        (r"leetcode|codeforces|contest|algorithm|problem", ("Competitive Programming", "Contests, Ratings & Problem Sets")),
        (r".*", ("Language Docs & Metadata", "Programming Trivia & Specs")),
    ],
    "Science & Math": [
        (r"nasa|spacex|space|astronomy|iss|mars|planet|asteroid|launch", ("Space & Astronomy", "NASA, SpaceX, Satellites & Launches")),
        (r"math|newton|number|prime|equation|wolfram", ("Mathematics & Computation", "Symbolic Math, Numbers & Solvers")),
        (r"arxiv|doi|crossref|semantic scholar|orcid|pubmed", ("Academic Papers & Citations", "Preprints, DOIs & Scholarly Graphs")),
        (r"chem|periodic|molecule|physics|cern", ("Physics & Chemistry", "Elements, Molecules & Lab Data")),
        (r".*", ("General Scientific Datasets", "Units, Constants & Research")),
    ],
    "Security": [
        (r"cve|nvd|vuln|osv|advisory|exploit", ("Vulnerabilities & Advisories", "CVE Databases & Package Audits")),
        (r"pwned|breach|password|leak|credential", ("Breach & Credential Monitoring", "Leaked Passwords & Account Checks")),
        (r"shodan|censys|ssl|tls|cert|scan|ip", ("Attack Surface & Network Recon", "Port Scanners, Certificates & IPs")),
        (r".*", ("Cybersecurity & Threat Feeds", "Phishing, Malware & Defense")),
    ],
    "Shopping": [
        (r"amazon|ebay|shopify|etsy|bestbuy|walmart|product|price", ("E-Commerce & Marketplaces", "Product Catalogs, Pricing & Orders")),
        (r"barcode|upc|ean|gtin", ("Product Identifiers", "UPC/EAN Barcode Lookups")),
        (r".*", ("Retail & Consumer Deals", "Coupons, Brands & Storefronts")),
    ],
    "Social": [
        (r"discord|slack|telegram|whatsapp|matrix|chat", ("Messaging & Community Chat", "Bots, Webhooks & Chat Platforms")),
        (r"twitter|reddit|mastodon|bluesky|instagram|tiktok|linkedin", ("Social Networks & Microblogging", "Posts, Feeds & Social Graphs")),
        (r".*", ("Social Tools & Embeds", "Sharing, Profiles & Moderation")),
    ],
    "Sports & Fitness": [
        (r"football|soccer|premier|fifa|uefa|laliga", ("Football / Soccer", "Leagues, Fixtures, Lineups & Scores")),
        (r"nba|nfl|mlb|nhl|cricket|ipl|tennis|f1|formula|ergast|ufc", ("Major League & Motorsports", "Cricket, NBA, NFL, F1 & Combat Sports")),
        (r"strava|fitbit|workout|exercise|fitness|health", ("Fitness & Activity Tracking", "Workouts, Telemetry & Wearables")),
        (r".*", ("Multi-Sport Scores & Stats", "Live Scoreboards & Standings")),
    ],
    "Test Data": [
        (r"user|person|name|avatar|profile|randomuser", ("Mock Users & Profiles", "Fake Identities, Names & Avatars")),
        (r"json|placeholder|faker|mock|dummy|lorem", ("Mock REST APIs & Payloads", "Fake JSON Endpoints & Lorem Ipsum")),
        (r".*", ("Synthetic Test Datasets", "QA & Prototyping Fixtures")),
    ],
    "Text Analysis": [
        (r"translate|deepl|libretranslate|detect|language", ("Translation & Language Detection", "Machine Translation & Script ID")),
        (r"sentiment|nlp|entity|keyword|summarize|grammar", ("NLP, Sentiment & Grammar", "Tone Analysis, Extraction & Proofing")),
        (r".*", ("Text Processing Utilities", "Readability & String Analytics")),
    ],
    "Tracking": [
        (r"post|parcel|ship|fedex|ups|dhl|usps|courier|track", ("Parcel & Courier Logistics", "Shipment Tracking & Delivery Status")),
        (r".*", ("Asset & Fleet Telemetry", "Real-Time Location Tracking")),
    ],
    "Transportation": [
        (r"flight|aviation|aircraft|opensky|airport|airline", ("Aviation & Flight Tracking", "Live ADS-B, Airports & Schedules")),
        (r"train|rail|metro|bus|transit|gtfs|subway", ("Public Transit & Rail", "Timetables, Live Arrivals & GTFS")),
        (r"bike|scooter|uber|lyft|ev|charge|charging", ("Micromobility & EV Charging", "Bike-Share & EV Charger Networks")),
        (r"route|osrm|traffic|map|navigation", ("Routing & Traffic", "Turn-by-Turn & Road Conditions")),
        (r".*", ("Mobility & Transport Data", "Vehicles & Fleet APIs")),
    ],
    "URL Shorteners": [
        (r".*", ("Link Shortening & Analytics", "Short URLs, Redirects & Click Stats")),
    ],
    "Vehicle": [
        (r"vin|nhtsa|car|auto|make|model|recall|spec", ("Automotive Specs & VIN Lookup", "Vehicle Decoding, Recalls & Trims")),
        (r".*", ("Fleet & Vehicle Telemetry", "Registration & EV Data")),
    ],
    "Video": [
        (r"movie|film|tmdb|omdb|imdb|tv|show|tvmaze|series", ("Movies & TV Databases", "Cast, Ratings, Trailers & Episode Guides")),
        (r"youtube|vimeo|twitch|dailymotion|stream", ("Video Streaming Platforms", "Channels, Live Streams & Analytics")),
        (r".*", ("Video Processing & Stock Footage", "Clips, Subtitles & Transcoding")),
    ],
    "Weather": [
        (r"air|aqi|uv|pollen|ozone", ("Air Quality, UV & Pollen", "Atmospheric & Environmental Alerts")),
        (r"climate|historical|archive|noaa", ("Climate & Historical Weather", "Long-Term Meteorological Records")),
        (r".*", ("Forecasts & Current Weather", "Hourly/Daily Forecasts & Radar")),
    ],
}

def classify_api(category: str, name: str, desc: str) -> tuple[str, str]:
    text = f"{name} {desc}".lower()
    rules = SUB_RULES.get(category)
    if not rules:
        return (f"{category} Core", "Standard REST Endpoints")
    for pattern, labels in rules:
        if re.search(pattern, text):
            return labels
    return (f"{category} Core", "Standard REST Endpoints")

def build_2026_database():
    md_text = README_PATH.read_text(encoding="utf-8")
    apis = []
    seen_urls = set()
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
            name = match.group("name").strip()
            url = match.group("url").strip()
            desc = match.group("desc").strip()
            sub_cat, sub_sub = classify_api(current_category, name, desc)
            seen_urls.add(url.rstrip("/"))
            apis.append({
                "category": current_category,
                "sub_category": sub_cat,
                "sub_sub_category": sub_sub,
                "name": name,
                "url": url,
                "description": desc,
                "auth": match.group("auth").strip().strip("`"),
                "https": match.group("https").strip(),
                "cors": match.group("cors").strip(),
            })

    # Inject curated 2026 Health taxonomy & Modern 2026 Expansion Pack
    for row in HEALTH_APIS + MODERN_2026_APIS:
        norm_url = row[4].rstrip("/")
        if norm_url not in seen_urls:
            seen_urls.add(norm_url)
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
    conn.execute("CREATE INDEX idx_cat ON apis(category);")
    conn.execute("CREATE INDEX idx_sub ON apis(category, sub_category);")
    conn.executemany(
        """INSERT INTO apis
           (category, sub_category, sub_sub_category, name, url, description, auth, https, cors)
           VALUES (:category, :sub_category, :sub_sub_category, :name, :url, :description, :auth, :https, :cors)""",
        apis,
    )
    conn.commit()

    cats = conn.execute("SELECT COUNT(DISTINCT category) FROM apis").fetchone()[0]
    subs = conn.execute("SELECT COUNT(DISTINCT category || '|' || sub_category) FROM apis").fetchone()[0]
    sub_subs = conn.execute("SELECT COUNT(DISTINCT category || '|' || sub_category || '|' || sub_sub_category) FROM apis").fetchone()[0]
    conn.close()

    print(f"2026 Full Upgrade Complete:")
    print(f"  - Total APIs: {len(apis)}")
    print(f"  - Categories: {cats}")
    print(f"  - Sub-Categories: {subs}")
    print(f"  - Sub-Sub-Categories: {sub_subs}")

if __name__ == "__main__":
    build_2026_database()
