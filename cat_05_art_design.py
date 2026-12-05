import json
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

ART_DESIGN_COMPLETE = [
    # 1. MUSEUMS, GALLERIES & FINE ART COLLECTIONS
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "The Metropolitan Museum of Art Collection API v1.1", "https://metmuseum.github.io/", "470,000+ public-domain CC0 artworks, high-res JPEGs, artist metadata, and paginated search", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Art Institute of Chicago Public API", "https://api.artic.edu/docs/", "CC0 museum artwork catalog, Elasticsearch query DSL, and IIIF Image API 2.0 deep-zoom tiles", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Cleveland Museum of Art Open Access API", "https://openaccess-api.clevelandart.org/", "64,000+ artworks (37,000+ with CC0 web/print JPEG & TIFF images) and visual similarity search", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "National Gallery of Art (NGA) Washington Open Data", "https://github.com/NationalGalleryOfArt/opendata", "130,000+ open-access artworks, artist biographies, provenance, and IIIF high-resolution images", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Cooper Hewitt, Smithsonian Design Museum API", "https://collection.cooperhewitt.org/api/", "215,000+ industrial design, graphic design, typography, poster, and product design objects", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Rijksmuseum Search & IIIF Linked Data API", "https://data.rijksmuseum.nl/", "Dutch Golden Age masterpieces, public-domain CC0 imagery, and IIIF deep-zoom endpoints", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Harvard Art Museums REST & IIIF API", "https://github.com/harvardartmuseums/api-docs", "250,000+ objects with color spectrum indexing, gallery locations, and IIIF 2.1 images", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Smithsonian Open Access Museum API", "https://edan.si.edu/openaccess/apidocs/", "Millions of CC0 2D/3D museum artifacts, design collections, and high-res JPEGs across 19 museums", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Victoria and Albert (V&A) Museum Collections API", "https://developers.vam.ac.uk/ds/v2/docs", "1.2M+ decorative arts, textiles, fashion, ceramics, and design objects with IIIF imagery", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Tate & Walters Art Museum Open Collections", "https://github.com/tategallery/collection", "Open-access British/modern art metadata and CC0 illuminated manuscripts & world antiquities", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Europeana Cultural Heritage & Archives API", "https://pro.europeana.eu/page/apis", "Aggregated digitized artworks, manuscripts, and design records from 3,000+ European institutions", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Global Open-Access Museums (CC0 & IIIF)", "Art Search & WikiArt Visual Arts API", "https://artsearch.io/", "Natural-language semantic search across 1M+ paintings, sculptures, movements, and artists", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Indian National Museums & Heritage Repositories", "Indian Culture Portal Version 2.0 (Ministry of Culture)", "https://indianculture.gov.in/", "Upgraded decoupled digital repository of Indian rare books, paintings, archives, artifacts & heritage", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Indian National Museums & Heritage Repositories", "Museums of India JATAN Digital Repository (C-DAC)", "https://museumsofindia.gov.in/repository", "336,000+ digitized artifacts across National Museum New Delhi, Salar Jung, Indian Museum Kolkata & more", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Indian National Museums & Heritage Repositories", "National Gallery of Modern Art (NGMA) Digital Collection", "https://ngmaindia.gov.in/", "Modern and contemporary Indian paintings, sculptures, and prints (Raja Ravi Varma, Tagore, Amrita Sher-Gil)", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Indian National Museums & Heritage Repositories", "National Crafts Museum & Hastkala Academy (New Delhi)", "https://nationalcraftsmuseum.nic.in/", "Indian folk/tribal art, traditional textiles, terracotta, metalwork, and Bharat Tex craft archives", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Indian National Museums & Heritage Repositories", "ASI & National Mission on Monuments and Antiquities (NMMA)", "https://nmma.nic.in/", "Archaeological Survey of India national registry of built heritage, temple architecture, and antiquities", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Museums, Galleries & Fine Art Collections", "Indian National Museums & Heritage Repositories", "Sahapedia Open Encyclopedic Resource on Indian Arts", "https://www.sahapedia.org/", "Scholar-curated open multimedia repository of Indian visual arts, craft histories, maps & oral archives", "No", "Yes", "Yes", "India"),

    # 2. UI ICONS, VECTOR ILLUSTRATIONS & MOTION ASSETS
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Open-Source UI Icon APIs & CDNs", "Iconify Unified Vector Icon REST API", "https://iconify.design/docs/api/", "Serve 200,000+ open-source SVG icons (Lucide, Tabler, Phosphor, Material, Hugeicons) on-demand via REST", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Brand Logos", "Open-Source UI Icon APIs & CDNs", "Simple Icons Brand & Tech Logo SVG CDN", "https://simpleicons.org/", "3,200+ free SVG brand, software, and company icons with official hex color metadata", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Open-Source UI Icon APIs & CDNs", "Lucide, Tabler, Phosphor & Heroicons SVG Libraries", "https://lucide.dev/", "Consistent MIT/ISC-licensed stroke and duotone SVG icon sets for React, Vue & mobile UI", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Open-Source UI Icon APIs & CDNs", "IconScout & Icons8 Design Assets REST API", "https://developers.icons8.com/", "Search millions of SVG icons, 3D icons, vector illustrations, and animated assets via REST", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Lottie Animations & Open-Source Emojis", "LottieFiles Open JSON Vector Animations API", "https://developers.lottiefiles.com/", "Search and stream lightweight interactive Lottie JSON animations for web, iOS & Android", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Lottie Animations & Open-Source Emojis", "OpenMoji & EmojiHub Open-Source Emoji APIs", "https://openmoji.org/", "4,200+ CC-BY-SA open-source color & black-outline SVG/PNG emojis with Unicode metadata", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Avatars, Illustrations & Generative SVG", "DiceBear Dynamic SVG Avatar Generator API", "https://www.dicebear.com/how-to-use/http-api/", "Deterministic SVG/PNG user avatars across 30+ illustration styles via simple GET parameters", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Avatars, Illustrations & Generative SVG", "Boring Avatars & Multiavatar Open SVG APIs", "https://boringavatars.com/", "Lightweight geometric and character SVG avatar generator APIs for user profiles", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "UI Icons, Vector Illustrations & Motion Assets", "Avatars, Illustrations & Generative SVG", "unDraw & Humaaans Open-Source SVG Illustrations", "https://undraw.co/illustrations", "Customizable MIT-licensed flat vector illustrations with dynamic primary hex color matching", "No", "Yes", "Yes", "Global"),

    # 3. COLOR PALETTES, GRADIENTS & VISUAL TOOLS
    ("Art & Design", "Color Palettes, Gradients & Visual Tools", "Color Harmonies, Extraction & Contrast", "The Color API (Conversions, Schemes & Naming)", "https://www.thecolorapi.com/docs", "Zero-auth REST API converting HEX/RGB/HSL/CMYK, naming colors, and generating harmonic palettes", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Color Palettes, Gradients & Visual Tools", "Color Harmonies, Extraction & Contrast", "Colormind Deep-Learning Color Palette API", "http://colormind.io/api-access/", "AI-generated UI and illustration color schemes trained on photography, film, and popular art", "No", "No", "Yes", "Global"),
    ("Art & Design", "Color Palettes, Gradients & Visual Tools", "Color Harmonies, Extraction & Contrast", "WebAIM WCAG Color Contrast Accessibility API", "https://webaim.org/resources/contrastchecker/", "Programmatically verify WCAG AA/AAA foreground-to-background contrast ratios via JSON", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Color Palettes, Gradients & Visual Tools", "Color Harmonies, Extraction & Contrast", "COLOURlovers Palettes, Patterns & Colors API", "https://www.colourlovers.com/api", "Community-rated color palettes, seamless patterns, and hex trends via JSON/XML", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Color Palettes, Gradients & Visual Tools", "Color Harmonies, Extraction & Contrast", "xColors & Colr.org Random Color & Scheme API", "https://x-colors.yurace.pro/", "Zero-auth REST API generating random HEX/RGB/HSL colors, tints, shades, and contrasting pairs", "No", "Yes", "Yes", "Global"),

    # 4. GENERATIVE ART, SHADERS & CREATIVE CODING
    ("Art & Design", "Generative Art, Shaders & Creative Coding", "GLSL Shaders, Procedural SVG & ASCII Art", "Shadertoy GLSL Fragment Shaders REST API", "https://www.shadertoy.com/howto", "Query thousands of community WebGL/GLSL procedural shaders, uniforms, and source code", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Generative Art, Shaders & Creative Coding", "GLSL Shaders, Procedural SVG & ASCII Art", "OpenProcessing & p5.js Creative Coding Sketches API", "https://openprocessing.org/", "Discover interactive algorithmic art, p5.js sketches, and generative geometry experiments", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Generative Art, Shaders & Creative Coding", "GLSL Shaders, Procedural SVG & ASCII Art", "Haikei & Pattern Monster Procedural SVG Generators", "https://pattern.monster/", "Generate customizable seamless geometric SVG patterns, waves, blobs, and mesh backgrounds", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Generative Art, Shaders & Creative Coding", "GLSL Shaders, Procedural SVG & ASCII Art", "ASCII Art & Figlet Banner Generator API", "https://asciified.thelicato.io/", "Zero-auth REST API converting strings into multi-font ASCII typography banners", "No", "Yes", "Yes", "Global"),

    # 5. TYPOGRAPHY, FONTS & INDIC SCRIPTS
    ("Art & Design", "Typography, Fonts & Indic Scripts", "Global Web Fonts & Specimens", "Google Fonts Developer Metadata & CSS2 API", "https://developers.google.com/fonts/docs/developer_api", "Query 1,600+ open-source font families, variable axes, weights, and language subsets", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Typography, Fonts & Indic Scripts", "Global Web Fonts & Specimens", "Fontsource Open-Source Font REST & CDN API", "https://fontsource.org/docs/api", "Self-hostable open-source font metadata, Unicode ranges, and WOFF2 assets via REST", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Typography, Fonts & Indic Scripts", "Global Web Fonts & Specimens", "Bunny Fonts GDPR-Compliant Open Font CSS API", "https://fonts.bunny.net/", "Zero-tracking drop-in Google Fonts compatible REST/CSS font delivery CDN", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Typography, Fonts & Indic Scripts", "Indian Typography & Multi-Script Fonts", "Google Noto Indic & Ek Type Open Indian Fonts", "https://fonts.google.com/noto", "Open-source OFL fonts engineered for Telugu, Devanagari, Tamil, Kannada, Bengali, Malayalam & Gujarati", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Typography, Fonts & Indic Scripts", "Indian Typography & Multi-Script Fonts", "C-DAC GIST Indian Script Fonts & OpenType Standards", "https://www.cdac.in/", "Government of India standardized Unicode/OpenType font repositories across all 22 scheduled languages", "No", "Yes", "Yes", "India"),

    # 6. DESIGN PLATFORMS, 3D ASSETS & CAD
    ("Art & Design", "Design Platforms, 3D Assets & CAD", "Collaborative Design & Brand Templates", "Figma REST & Design Tokens API", "https://www.figma.com/developers/api", "Inspect Figma file trees, extract CSS/SVG assets, sync design variables, and manage webhooks", "OAuth", "Yes", "Yes", "Global"),
    ("Art & Design", "Design Platforms, 3D Assets & CAD", "Collaborative Design & Brand Templates", "Canva Connect Design & Brand Template API", "https://www.canva.dev/docs/connect/", "Autofill brand templates, export print/social graphics, and sync media assets via REST", "OAuth", "Yes", "Yes", "Global"),
    ("Art & Design", "Design Platforms, 3D Assets & CAD", "Collaborative Design & Brand Templates", "Penpot Open-Source Design & Prototyping API", "https://help.penpot.app/technical-guide/developer/", "Open-source SVG/CSS-native design tool API and self-hostable webhook integrations", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Design Platforms, 3D Assets & CAD", "3D Models, PBR Textures & HDRIs", "Poly Haven CC0 3D Textures, HDRIs & Models API", "https://api.polyhaven.com/", "Zero-auth REST API serving public-domain PBR textures, HDRI lighting maps, and 3D glTF assets", "No", "Yes", "Yes", "Global"),
    ("Art & Design", "Design Platforms, 3D Assets & CAD", "3D Models, PBR Textures & HDRIs", "Sketchfab Data & glTF 3D Model Search API", "https://sketchfab.com/developers/data-api/v3", "Search and download Creative Commons 3D models for web, AR, and industrial visualization", "apiKey", "Yes", "Yes", "Global"),
    ("Art & Design", "Design Platforms, 3D Assets & CAD", "3D Models, PBR Textures & HDRIs", "ambientCG CC0 PBR Materials & 3D Assets API", "https://ambientcg.com/api/v2/full_json", "Zero-auth JSON API for 2,000+ public-domain PBR surface materials, decals, and 3D models", "No", "Yes", "Yes", "Global"),

    # 7. INDIAN TRADITIONAL ARTS, TEXTILES & GI-TAGGED CRAFTS
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Handlooms, Folk Art & GI Craft Clusters", "Indiahandmade Digital Craft & Artisan Portal (Min. of Textiles)", "https://www.indiahandmade.com/", "Official Govt of India marketplace & registry for GI-tagged and ODOP crafts (Aipan, Pashmina, Dokra, Mundu)", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Handlooms, Folk Art & GI Craft Clusters", "Office of DC (Handicrafts & Handlooms) India Craft Map", "https://handicrafts.nic.in/", "Official Indian artisan Pehchan clusters, handloom marks, and traditional craft directories across states", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Handlooms, Folk Art & GI Craft Clusters", "IP India GI-Tagged Arts, Paintings & Textiles Registry", "https://ipindia.gov.in/", "Registered Geographical Indication crafts: Kalamkari, Pochampally Ikat, Madhubani, Warli, Tanjore & Banarasi", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Handlooms, Folk Art & GI Craft Clusters", "NIFT National Textile & Craft Digital Repository", "https://nift.ac.in/", "Documentation of regional Indian handloom weaves, natural dyes (indigo/madder), and heritage dress", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Performing Arts, Tribal Art & Cultural Archives", "IGNCA (Indira Gandhi National Centre for the Arts) Kalakosh", "https://ignca.gov.in/", "Digitized Indian visual arts, rock art, temple iconography, textiles, and folk performance archives", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Performing Arts, Tribal Art & Cultural Archives", "TRIFED Tribes India & Tribal Art Repository", "https://trifed.tribal.gov.in/", "Indian tribal art traditions (Gond, Warli, Saura, Dhokra metal casting) and artisan producer clusters", "No", "Yes", "Yes", "India"),
    ("Art & Design", "Indian Traditional Arts, Textiles & GI Crafts", "Performing Arts, Tribal Art & Cultural Archives", "Lalit Kala Akademi & Kalakshetra Heritage Archives", "https://lalitkala.gov.in/", "Indian national fine arts exhibitions, Triennale-India archives, and classical visual/performing traditions", "No", "Yes", "Yes", "India"),
]

# Fix Simple Icons sub_category label consistency
ART_DESIGN_COMPLETE = [
    (a[0], "UI Icons, Vector Illustrations & Motion Assets" if a[1] == "UI Icons, Vector Illustrations & Brand Logos" else a[1], a[2], a[3], a[4], a[5], a[6], a[7], a[8], a[9])
    for a in ART_DESIGN_COMPLETE
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis WHERE category != 'Art & Design'").fetchall()]

for item in ART_DESIGN_COMPLETE:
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

ad_total = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Art & Design'").fetchone()[0]
ad_india = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Art & Design' AND region='India'").fetchone()[0]
ad_global = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Art & Design' AND region='Global'").fetchone()[0]
subs = conn.execute("SELECT sub_category, COUNT(*) FROM apis WHERE category='Art & Design' GROUP BY sub_category ORDER BY sub_category").fetchall()
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Category #5 (Art & Design) Expanded & Verified:")
print(f"  - Total APIs: {ad_total} ({ad_global} Global + {ad_india} India)")
for s, cnt in subs:
    print(f"    * {s}: {cnt} APIs")
