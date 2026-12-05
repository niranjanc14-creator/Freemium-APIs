import json
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

ANIMALS_COMPLETE = [
    # 1. WILDLIFE, BIODIVERSITY & CONSERVATION
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "GBIF (Global Biodiversity Information Facility) API", "https://www.gbif.org/developer/summary", "2.5B+ global species occurrence records, taxonomic backbone, and museum specimens with zero key", "No", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "iNaturalist Citizen Science & Species ID API", "https://api.inaturalist.org/v1/docs/", "Community wildlife observations, computer-vision species suggestions, and geo-tagged taxa", "No", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "IUCN Red List of Threatened Species API", "https://apiv3.iucnredlist.org/", "Global conservation status, population trends, habitats, and threats for endangered animals", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "CITES Species+ Wildlife Trade & Appendix API", "https://api.speciesplus.net/", "International wildlife trade restrictions, CITES Appendices I/II/III, and protected species listings", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "Catalogue of Life (COL) ChecklistBank API", "https://api.checklistbank.org/", "Authoritative global taxonomic index of all known living and extinct animal species", "No", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "Encyclopedia of Life (EOL) TraitBank API", "https://eol.org/docs/what-is-eol/data-services", "Ecological traits, body mass, diet, lifespan, and taxonomy across millions of species", "No", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Global Taxonomic & Citizen-Science Registries", "NCBI Taxonomy & Animal Reference Genomes API", "https://www.ncbi.nlm.nih.gov/datasets/docs/v2/api/", "Complete animal reference genomes, mitochondrial DNA, and taxonomic lineage trees", "No", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Wildlife Telemetry, Camera Traps & Bioacoustics", "Movebank Animal Tracking & GPS Telemetry API", "https://www.movebank.org/cms/movebank-content/api", "Global wildlife migration tracks, satellite collar telemetry, and movement ecology datasets", "OAuth", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Wildlife Telemetry, Camera Traps & Bioacoustics", "Wildlife Insights AI Camera-Trap Platform", "https://www.wildlifeinsights.org/", "Centralized camera-trap wildlife detections with automated AI species classification", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Wildlife Telemetry, Camera Traps & Bioacoustics", "NOAA Passive Acoustic Cetacean Map (PACM)", "https://www.fisheries.noaa.gov/resource/data/passive-acoustic-cetacean-map", "Marine mammal whale and dolphin acoustic detection datasets across ocean basins", "No", "Yes", "Yes", "Global"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Indian Wildlife, Tigers & Forest Biodiversity", "Wildlife Institute of India (WII) & NTCA Tiger Census", "https://wii.gov.in/", "All-India Tiger Estimation, leopard/elephant status, and protected area wildlife surveys", "No", "Yes", "Yes", "India"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Indian Wildlife, Tigers & Forest Biodiversity", "India Biodiversity Portal (IBP) Open Species API", "https://indiabiodiversity.org/", "Open-access species pages, geo-tagged sightings, and endemic fauna maps across Indian states", "No", "Yes", "Yes", "India"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Indian Wildlife, Tigers & Forest Biodiversity", "Zoological Survey of India (ZSI) Fauna Checklist", "https://zsi.gov.in/", "Official taxonomic checklist of Indian mammals, reptiles, amphibians, insects, and endemic fauna", "No", "Yes", "Yes", "India"),
    ("Animals", "Wildlife, Biodiversity & Conservation", "Indian Wildlife, Tigers & Forest Biodiversity", "Central Zoo Authority (CZA) Indian Zoo Inventory", "https://cza.nic.in/", "Recognized Indian zoological parks, captive breeding programs, and endangered species inventories", "No", "Yes", "Yes", "India"),

    # 2. AVIAN & ORNITHOLOGY
    ("Animals", "Avian & Ornithology", "Global Bird Sightings & Acoustics", "Cornell Lab eBird REST API v2", "https://documenter.getpostman.com/view/664302/S1ENwy59", "Real-time bird observations, regional species checklists, hotspots, and migration data", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Avian & Ornithology", "Global Bird Sightings & Acoustics", "Xeno-Canto Bird & Wildlife Sound Recordings API", "https://xeno-canto.org/explore/api", "750,000+ geo-tagged bird vocalizations, songs, and spectrograms from around the world", "No", "Yes", "Yes", "Global"),
    ("Animals", "Avian & Ornithology", "Global Bird Sightings & Acoustics", "BirdNET Acoustic Bird Species Classifier", "https://birdnet.cornell.edu/", "Open-source bioacoustic AI identifying 6,000+ bird species from field audio recordings", "No", "Yes", "Yes", "Global"),
    ("Animals", "Avian & Ornithology", "Global Bird Sightings & Acoustics", "Avibase World Bird Database", "https://avibase.bsc-eoc.org/", "10,000+ bird species taxonomy, regional checklists, and historical nomenclature", "No", "Yes", "Yes", "Global"),
    ("Animals", "Avian & Ornithology", "Indian Ornithology & Migratory Flyways", "eBird India & SACON Wetland Bird Checklists", "https://ebird.org/india/", "State/district Indian bird checklists, Asian Waterbird Census, and Central Asian Flyway data", "apiKey", "Yes", "Yes", "India"),

    # 3. AQUATIC, MARINE & FISHERIES (Finfish, Prawns/Shrimp, Crabs, Pearl Oysters/Molluscs, Corals & Deep Sea)
    ("Animals", "Aquatic, Marine & Fisheries", "Crustaceans (Prawns, Shrimp, Crabs & Lobsters)", "ICAR-CIBA Shrimp & Mud Crab Aquaculture Portal (India)", "https://ciba.res.in/", "Brackishwater L. vannamei, Black Tiger shrimp & mud crab farming advisories, disease diagnostics & hatcheries", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Crustaceans (Prawns, Shrimp, Crabs & Lobsters)", "MPEDA Indian Shrimp, Crab & Seafood Export Data", "https://mpeda.gov.in/", "Item/market/port-wise Indian frozen shrimp, scampi, crab & lobster export stats and EU-approved units", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Crustaceans (Prawns, Shrimp, Crabs & Lobsters)", "Coastal Aquaculture Authority (CAA) India Registry", "https://caa.gov.in/", "Registered Indian coastal shrimp/crab farms, SPF broodstock suppliers, and hatchery approvals", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Crustaceans (Prawns, Shrimp, Crabs & Lobsters)", "RGCA (Rajiv Gandhi Centre for Aquaculture) Hatchery Portal", "https://www.rgca.org.in/", "MPEDA technology arm for mud crab, sea bass, cobia, and GIFT tilapia seed production in India", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Crustaceans (Prawns, Shrimp, Crabs & Lobsters)", "DecaNet (World Register of Marine Decapoda)", "https://www.decanet.info/", "Global taxonomic database for all prawns, shrimps, crabs, lobsters, and hermit crabs", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Molluscs, Shellfish & Pearl Oysters", "MolluscDB (Pearl Oyster, Bivalve & Shell Genome DB)", "https://molluscdb.org/", "Genomic, transcriptome, and shell biomineralization database for pearl oysters, clams, mussels & scallops", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Molluscs, Shellfish & Pearl Oysters", "WoRMS MolluscaBase (Shells, Pearls & Cephalopods)", "https://www.molluscabase.org/", "Global taxonomic registry for pearl oysters (Pinctada), cowries, conchs, squids, octopuses & bivalves", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Molluscs, Shellfish & Pearl Oysters", "SeaLifeBase Non-Fish Marine Organism Database", "https://www.sealifebase.ca/", "Biology, ecology, and aquaculture parameters for crustaceans, molluscs, pearls, sponges & echinoderms", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Molluscs, Shellfish & Pearl Oysters", "ICAR-CMFRI Pearl Oyster, Mussel & Clam Mariculture", "https://www.cmfri.org.in/", "Indian marine pearl culture (Pinctada fucata), green mussel, edible oyster & coastal shellfish stock data", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Molluscs, Shellfish & Pearl Oysters", "FAO uFiSH Global Fish & Shellfish Composition DB", "https://www.fao.org/infoods/", "Global nutritional and species composition profiles across finfish, crustaceans, and bivalve molluscs", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Deep-Sea, Corals & Marine Ecosystems", "Allen Coral Atlas & NOAA Coral Reef Watch API", "https://allencoralatlas.org/", "Global coral reef benthic habitat maps, bleaching heat stress alerts, and reef ecosystem telemetry", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Deep-Sea, Corals & Marine Ecosystems", "Reef Life Survey (RLS) Global Reef Biodiversity", "https://reeflifesurvey.com/", "Standardized global visual census of reef fishes, corals, and mobile marine invertebrates", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Deep-Sea, Corals & Marine Ecosystems", "CMLRE Indian Ocean Deep-Sea & Coral Reef Surveys", "https://www.cmlre.gov.in/", "MoES India deep-sea benthic fauna, Lakshadweep/Andaman coral reefs, and marine biodiversity datasets", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "WoRMS (World Register of Marine Species) REST API", "https://www.marinespecies.org/rest/", "Authoritative taxonomic classification and nomenclature for all marine organisms", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "OBIS (Ocean Biodiversity Information System) API", "https://api.obis.org/", "Global marine species distribution, depth profiles, and ocean biogeography records", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "FishBase Open Taxonomic & Aquaculture Datasets", "https://www.fishbase.se/", "35,000+ finfish species growth parameters, feeding habits, aquaculture traits & water tolerances", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "NOAA FishWatch Sustainable Seafood API", "https://www.fishwatch.gov/", "Population status, harvest rates, nutritional profiles, and sustainability of marine species", "No", "Yes", "Yes", "Global"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "NFDB & ICAR-CIFA Indian Freshwater Aquaculture Portal", "https://nfdb.gov.in/", "Indian freshwater aquaculture (IMC, scampi prawn, Pangasius, Tilapia) brood banks & advisories", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "ICAR-CIFT Indian Post-Harvest Seafood & Gear Portal", "https://cift.res.in/", "Indian seafood quality standards, cold-chain processing protocols, and responsible fishing gear data", "No", "Yes", "Yes", "India"),
    ("Animals", "Aquatic, Marine & Fisheries", "Finfish Taxonomy & Sustainable Fisheries", "INCOIS Potential Fishing Zones (PFZ) Advisories", "https://incois.gov.in/", "Satellite-derived Indian coastal fish aggregation zones, sea surface temperature & tuna advisories", "No", "Yes", "Yes", "India"),

    # 4. HERPETOLOGY, AMPHIBIANS & REPTILES
    ("Animals", "Herpetology, Amphibians & Reptiles", "Global Reptiles & Amphibians", "The Reptile Database (Snakes, Lizards, Turtles & Crocs)", "https://reptile-database.reptarium.cz/", "Complete global taxonomic catalog of 12,000+ reptiles, geographic distributions, and synonymy", "No", "Yes", "Yes", "Global"),
    ("Animals", "Herpetology, Amphibians & Reptiles", "Global Reptiles & Amphibians", "AmphibiaWeb Global Frogs, Toads & Salamanders API", "https://amphibiaweb.org/", "Global amphibian species biology, conservation status, audio calls, and distribution maps", "No", "Yes", "Yes", "Global"),
    ("Animals", "Herpetology, Amphibians & Reptiles", "Indian Snakes, Turtles & Crocodilians", "Indian Snakes & Herpetofauna Identification Portal", "https://indiansnakes.org/", "Venomous/non-venomous Indian snake identification, district distribution, and anti-venom directories", "No", "Yes", "Yes", "India"),
    ("Animals", "Herpetology, Amphibians & Reptiles", "Indian Snakes, Turtles & Crocodilians", "Madras Crocodile Bank & Indian Sea Turtle Conservation", "https://madrascrocodilebank.org/", "Indian crocodilian (Gharial, Mugger, Saltwater) conservation and Olive Ridley turtle nesting data", "No", "Yes", "Yes", "India"),

    # 5. BENEFICIAL INSECTS, APICULTURE & SERICULTURE
    ("Animals", "Beneficial Insects, Apiculture & Sericulture", "Entomology, Pollinators & Bees", "SCAN (Symbiota Collections of Arthropods Network)", "https://scan-bugs.org/", "30M+ entomology, pollinator, bee, and insect specimen occurrence records", "No", "Yes", "Yes", "Global"),
    ("Animals", "Beneficial Insects, Apiculture & Sericulture", "Entomology, Pollinators & Bees", "BeeMachine AI & DiscoverLife Pollinator Taxa", "https://www.discoverlife.org/", "Global wild bee species identification keys, host plant associations, and pollinator maps", "No", "Yes", "Yes", "Global"),
    ("Animals", "Beneficial Insects, Apiculture & Sericulture", "Indian Beekeeping (Apiculture) & Silk (Sericulture)", "National Bee Board (NBB) & Madhukranti Portal (India)", "https://nbb.gov.in/", "Indian beekeeper/apiary registration, honey traceability, and regional floral source datasets", "No", "Yes", "Yes", "India"),
    ("Animals", "Beneficial Insects, Apiculture & Sericulture", "Indian Beekeeping (Apiculture) & Silk (Sericulture)", "Central Silk Board (CSB) India Sericulture Portal", "https://csb.gov.in/", "Mulberry, Tasar, Eri, and Muga silkworm seed availability, cocoon market rates & host-plant data", "No", "Yes", "Yes", "India"),

    # 6. LIVESTOCK, DAIRY & VETERINARY HEALTH
    ("Animals", "Livestock, Dairy & Veterinary Health", "Global Veterinary & One Health Standards", "WOAH (WAHIS) World Animal Health Disease API", "https://wahis.woah.org/", "Global surveillance alerts for avian influenza, FMD, shrimp/fish pathogens, and livestock diseases", "No", "Yes", "Yes", "Global"),
    ("Animals", "Livestock, Dairy & Veterinary Health", "Global Veterinary & One Health Standards", "OpenFDA Animal & Veterinary Adverse Events API", "https://open.fda.gov/apis/animalandveterinary/event/", "Veterinary drug and animal feed adverse event reports across companion and livestock species", "No", "Yes", "Yes", "Global"),
    ("Animals", "Livestock, Dairy & Veterinary Health", "Indian Livestock, Breeds & Dairy", "ICAR-NBAGR Registered Indian Livestock & Poultry Breeds", "https://nbagr.icar.gov.in/", "Official registry of 200+ indigenous Indian cattle (Gir, Ongole, Sahiwal), buffalo, goat & poultry breeds", "No", "Yes", "Yes", "India"),
    ("Animals", "Livestock, Dairy & Veterinary Health", "Indian Livestock, Breeds & Dairy", "DAHD 20th Livestock Census & Fisheries Stats (data.gov.in)", "https://dahd.gov.in/", "State and district-wise Indian livestock population, milk/egg/meat production & veterinary infrastructure", "apiKey", "Yes", "Yes", "India"),
    ("Animals", "Livestock, Dairy & Veterinary Health", "Indian Livestock, Breeds & Dairy", "NDDB & INAPH Pashu Aadhaar Animal Tagging Framework", "https://www.nddb.coop/", "Indian 12-digit Bharat Pashudhan animal ear-tag identification, vaccination & milk yield standards", "No", "Yes", "Yes", "India"),
    ("Animals", "Livestock, Dairy & Veterinary Health", "Indian Livestock, Breeds & Dairy", "e-Pashuhaat & ICAR-NIVEDI Livestock Disease Forecast", "https://epashuhaat.gov.in/", "Indian bovine germplasm/breed marketplace and district-level livestock disease early-warning alerts", "No", "Yes", "Yes", "India"),

    # 7. COMPANION PETS, SHELTERS & ZOOS
    ("Animals", "Companion Pets, Shelters & Zoos", "Pet Adoption, Shelters & Welfare", "RescueGroups.org Animal Adoption REST API", "https://userguide.rescuegroups.org/display/APIDG/API+Developers+Guide+Home", "Search adoptable pets, shelter organizations, breeds, and animal welfare listings", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Pet Adoption, Shelters & Welfare", "Adopt-a-Pet Open Shelter Listings API", "https://www.adoptapet.com/", "Real-time adoptable dog, cat, and small animal shelter feeds by postal code", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Pet Adoption, Shelters & Welfare", "AWBI (Animal Welfare Board of India) Standards & Registry", "https://awbi.gov.in/", "Recognized Indian animal welfare organizations, ABC/ARV guidelines, and pet shop regulations", "No", "Yes", "Yes", "India"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Felines, Canines & Breed Catalogs", "TheDogAPI (Breeds, Temperament & Images)", "https://thedogapi.com/", "Detailed canine breed weights, lifespans, temperaments, and high-res photos", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Felines, Canines & Breed Catalogs", "TheCatAPI (Feline Breeds & Images)", "https://thecatapi.com/", "Feline breed traits, origin, intelligence scores, and curated cat imagery", "apiKey", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Felines, Canines & Breed Catalogs", "Dog CEO Open-Source Dog Breeds API", "https://dog.ceo/dog-api/", "Zero-auth REST API serving 20,000+ dog images organized by breed and sub-breed", "No", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Felines, Canines & Breed Catalogs", "Cataas (Cat as a Service) Dynamic Image API", "https://cataas.com/", "Zero-auth REST API for cat photos, GIFs, tags, and custom text overlays", "No", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Felines, Canines & Breed Catalogs", "MeowFacts & Cat Facts Open REST API", "https://meowfacts.herokuapp.com/", "Simple zero-auth JSON endpoints returning random feline trivia and facts", "No", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Felines, Canines & Breed Catalogs", "HTTP.cat & HTTP.dog Status Code Visualizers", "https://http.cat/", "Developer-favorite HTTP status code reference images featuring cats and dogs", "No", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Zoo Catalogs & Wildlife Media", "Zoo Animals Open REST API", "https://zoo-animal-api.herokuapp.com/", "Habitat, diet, lifespan, geographic range, and images for zoo animals", "No", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Zoo Catalogs & Wildlife Media", "RandomFox, RandomDuck & Shibe.online Image APIs", "https://randomfox.ca/floof/", "Zero-auth JSON APIs serving random wildlife and animal photos for UI placeholders", "No", "Yes", "Yes", "Global"),
    ("Animals", "Companion Pets, Shelters & Zoos", "Zoo Catalogs & Wildlife Media", "PlaceBear & Quokka.pics Placeholder APIs", "https://placebear.com/", "Dynamic bear and quokka placeholder images at custom dimensions", "No", "Yes", "Yes", "Global"),
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis WHERE category != 'Animals'").fetchall()]

for item in ANIMALS_COMPLETE:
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
        "region": item[9],
    })

conn.execute("DELETE FROM apis;")
conn.executemany(
    """INSERT INTO apis
       (category, sub_category, sub_sub_category, name, url, description, auth, https, cors, region)
       VALUES (:category, :sub_category, :sub_sub_category, :name, :url, :description, :auth, :https, :cors, :region)""",
    rows,
)
conn.commit()

an_total = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Animals'").fetchone()[0]
an_india = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Animals' AND region='India'").fetchone()[0]
an_global = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Animals' AND region='Global'").fetchone()[0]
subs = conn.execute("SELECT sub_category, COUNT(*) FROM apis WHERE category='Animals' GROUP BY sub_category ORDER BY sub_category").fetchall()
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Category #2 (Animals) Exhaustive Upgrade Verified:")
print(f"  - Total APIs: {an_total} ({an_global} Global + {an_india} India)")
for s, cnt in subs:
    print(f"    * {s}: {cnt} APIs")
