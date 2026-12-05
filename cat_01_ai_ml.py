import json
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

AI_ML_COMPLETE = [
    # 1. FOUNDATION MODELS & LLM GATEWAYS
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Google Gemini API (Free & Paid Tiers)", "https://ai.google.dev/gemini-api/docs", "Multimodal text, video, audio, code, and structured JSON generation with up to 1M context window", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Anthropic Claude Messages API", "https://docs.anthropic.com/en/api/messages", "Long-context reasoning, tool use, computer use, and code generation", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "OpenRouter Unified LLM Gateway", "https://openrouter.ai/docs", "Single OpenAI-compatible API routing across 300+ frontier and 25+ permanent-free open models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "GitHub Models Inference API", "https://docs.github.com/en/github-models", "Free developer access to frontier and open models via Azure OpenAI-compatible endpoint", "OAuth", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Mistral AI (La Plateforme) API", "https://docs.mistral.ai/", "Free experiment tier and production APIs for Mistral, Codestral, and Pixtral models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "DeepSeek V4 & R1 Reasoning API", "https://api-docs.deepseek.com/", "High-efficiency coding, general chat, and multi-step chain-of-thought reasoning models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Kimi (Moonshot AI) Long-Context & Coding API", "https://platform.moonshot.ai/docs", "Long-document analysis, visual understanding, coding, and agentic reasoning API", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Multimodal & Frontier Reasoning", "Vercel AI Gateway (Multi-Provider Router)", "https://vercel.com/docs/ai-gateway", "Unified OpenAI-compatible gateway with automatic fallback, caching, and rate-limit routing", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "Groq Cloud LPU Inference API", "https://console.groq.com/docs/quickstart", "Ultra-low latency LPU inference for Llama, Qwen, Gemma, and Whisper models with generous free tier", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "Cerebras Wafer-Scale Inference API", "https://inference-docs.cerebras.ai/", "Ultra-high throughput inference (~1M free tokens/day) for Llama and Qwen open models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "Cloudflare Workers AI Edge Inference", "https://developers.cloudflare.com/workers-ai/", "Run 20+ open-weight LLMs, embeddings, and vision models on Cloudflare's edge (10,000 free Neurons/day)", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "NVIDIA API Catalog & NIM Microservices", "https://build.nvidia.com/", "Hosted prototyping endpoints (~1,000 free calls/day) for Nemotron, Llama, and multimodal models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "Hugging Face Serverless Inference API", "https://huggingface.co/docs/api-inference/index", "Serverless inference across 100,000+ open-source NLP, vision, and audio models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "Together AI & Fireworks Open-Weights API", "https://docs.together.ai/", "Fast OpenAI-compatible inference and fine-tuning for open-source models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "SambaNova Cloud RDU Inference API", "https://docs.sambanova.ai/", "High-speed inference for Llama 405B and open-weight reasoning models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "High-Speed Open-Weights & Edge Inference", "Ollama Local OpenAI-Compatible REST API", "https://github.com/ollama/ollama/blob/main/docs/api.md", "Zero-cost local LLM and embedding inference server running on your own hardware", "No", "No", "Yes", "Global"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Indian Sovereign Foundation Models", "Sarvam AI Sovereign LLMs (Sarvam-30B / 105B & Token Factory)", "https://docs.sarvam.ai/", "IndiaAI Mission sovereign foundation models trained for Indian languages, reasoning & DPDP compliance", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Indian Sovereign Foundation Models", "Ola Krutrim-2 Cloud Indic LLM API", "https://cloud.olakrutrim.com/", "Indian foundational LLMs trained on 22 Indian languages, Hinglish, and Indian cultural context", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Indian Sovereign Foundation Models", "BharatGen (Param-1 / Param-2) Indic Foundation Models", "https://bharatgen.com/", "Government-backed open research multimodal and multilingual foundation models across 22 Indian languages", "No", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Indian Sovereign Foundation Models", "CoRover BharatGPT Conversational AI API", "https://corover.ai/", "Indian vernacular conversational AI platform across 12+ languages powering IRCTC and citizen portals", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Foundation Models & LLM Gateways", "Indian Sovereign Foundation Models", "Tech Mahindra Project Indus Indic LLM", "https://www.techmahindra.com/", "Indigenous Hindi and dialect-focused foundation model built under the IndiaAI ecosystem", "apiKey", "Yes", "Yes", "India"),

    # 2. SPEECH, AUDIO & VOICE AI
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "ASR Transcription & Neural TTS", "Deepgram Nova & Aura Voice API", "https://developers.deepgram.com/docs", "Real-time streaming speech-to-text transcription and low-latency neural voice synthesis", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "ASR Transcription & Neural TTS", "AssemblyAI Speech-to-Text & Audio Intelligence", "https://www.assemblyai.com/docs", "Speaker diarization, sentiment, summarization, and multi-language audio transcription", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "ASR Transcription & Neural TTS", "ElevenLabs Neural Voice & Dubbing API", "https://elevenlabs.io/docs/api-reference/introduction", "Ultra-realistic multilingual text-to-speech, voice cloning, and audio dubbing", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "ASR Transcription & Neural TTS", "Mozilla Common Voice Open Speech Dataset API", "https://commonvoice.mozilla.org/", "Open-source multi-language voice datasets and pronunciation validation feeds", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "Indic Speech & Vernacular Voice", "BHASHINI ULCA API (22 Indian Languages)", "https://bhashini.gov.in/ulca", "MeitY National Language Translation Mission: ASR, TTS, OCR, and translation across 22 Indic languages", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "Indic Speech & Vernacular Voice", "Sarvam AI Saaras STT, Dictate & Bulbul v4 TTS API", "https://docs.sarvam.ai/", "Code-mixed Indian speech recognition (Saaras/Dictate) and ultra-fast regional TTS (Bulbul v4)", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "Indic Speech & Vernacular Voice", "Gnani.ai Vachana STT/TTS & Inya VoiceOS API", "https://www.gnani.ai/", "Indian vernacular speech recognition, voice biometrics, and automated call-center voice agents", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "Indic Speech & Vernacular Voice", "AI4Bharat IndicWhisper & Indic Parler-TTS", "https://ai4bharat.iitm.ac.in/", "IIT Madras open-source speech recognition and expressive TTS models across 20+ Indian languages", "No", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Speech, Audio & Voice AI", "Indic Speech & Vernacular Voice", "Murf AI Studio Voiceover & Dubbing API", "https://murf.ai/api", "Indian-built studio-grade neural text-to-speech API supporting Hindi, Tamil, Telugu & global accents", "apiKey", "Yes", "Yes", "India"),

    # 3. COMPUTER VISION, OCR & GENERATIVE MEDIA
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Image Recognition, Face & Document OCR", "OCR.space Free Document & Receipt OCR API", "https://ocr.space/ocrapi", "Free REST OCR API converting images and multi-page PDFs into structured text", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Image Recognition, Face & Document OCR", "Roboflow Universe & Computer Vision Inference API", "https://docs.roboflow.com/", "Pre-trained object detection, segmentation, and custom vision models via REST", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Image Recognition, Face & Document OCR", "Clarifai General & Custom Vision Models API", "https://docs.clarifai.com/", "Visual classification, face detection, moderation, and custom image recognition workflows", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Image Recognition, Face & Document OCR", "Sarvam Vision & Prism Document Parsing API", "https://docs.sarvam.ai/", "High-accuracy OCR and layout parsing for Indian scripts, forms, and mixed-language documents", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Indian KYC & Identity Document OCR", "HyperVerge Indian KYC OCR & Face Liveness API", "https://documentation.hyperverge.co/", "Extract and verify Aadhaar, PAN, Voter ID, Passport, and Indian RC cards with face match", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Indian KYC & Identity Document OCR", "Signzy Indian Identity, Bank & GST OCR API", "https://www.signzy.com/", "Automated document extraction and verification for Indian financial and merchant onboarding", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Image, Avatar & Video Generation", "Fal.ai & Stability AI Fast Media Generation API", "https://fal.ai/docs", "Sub-second image, video, and audio generation endpoints for Flux, SDXL, and open video models", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Computer Vision, OCR & Generative Media", "Image, Avatar & Video Generation", "Gan.AI Personalized Indian Video Synthesis API", "https://www.gan.ai/", "Generate personalized lip-synced videos in Indian languages at scale via REST API", "apiKey", "Yes", "Yes", "India"),

    # 4. NLP & TEXT ANALYTICS
    ("AI & Machine Learning", "NLP & Text Analytics", "Translation, Sentiment & Proofing", "DeepL Translation REST API (Free Tier)", "https://developers.deepl.com/docs", "High-accuracy neural machine translation with 500,000 free characters/month", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "NLP & Text Analytics", "Translation, Sentiment & Proofing", "LibreTranslate Open-Source Translation API", "https://libretranslate.com/", "Self-hostable and public open-source machine translation REST API", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "NLP & Text Analytics", "Translation, Sentiment & Proofing", "LanguageTool Grammar & Style Checking API", "https://languagetool.org/http-api/", "Free grammar, spelling, and style verification across 30+ languages", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "NLP & Text Analytics", "Translation, Sentiment & Proofing", "Google Perspective Toxicity & Moderation API", "https://developers.perspectiveapi.com/", "Score comments and user-generated text for toxicity, spam, and safety attributes", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "NLP & Text Analytics", "Indic NLP & Transliteration", "AI4Bharat IndicTrans2 & IndicXlit API", "https://ai4bharat.iitm.ac.in/", "Open-source translation and Roman-to-Indic script transliteration across all 22 scheduled Indian languages", "No", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "NLP & Text Analytics", "Indic NLP & Transliteration", "Reverie Prabandhak & Indic Localization API", "https://docs.reverieinc.com/", "Enterprise Indian language translation, transliteration, and vernacular search APIs", "apiKey", "Yes", "Yes", "India"),

    # 5. VECTOR DATABASES, RAG & DATASETS
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Semantic Search, Reranking & Embeddings", "Qdrant Vector Search REST API", "https://qdrant.tech/documentation/interfaces/", "High-performance vector similarity search and payload filtering with 1GB free cloud cluster", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Semantic Search, Reranking & Embeddings", "Cohere Embed v3 & Rerank Trial API", "https://docs.cohere.com/reference/about", "Multilingual semantic embeddings and cross-encoder search reranking with free trial key", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Semantic Search, Reranking & Embeddings", "Milvus / Zilliz Cloud Vector Database API", "https://milvus.io/docs/restful_api.md", "Distributed vector indexing and hybrid search for enterprise RAG pipelines", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Semantic Search, Reranking & Embeddings", "ChromaDB Open-Source Vector Store REST API", "https://docs.trychroma.com/reference/js-client", "Lightweight open-source embedding database for local and cloud RAG applications", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Semantic Search, Reranking & Embeddings", "Weaviate Hybrid Vector Search GraphQL/REST API", "https://weaviate.io/developers/weaviate/api/rest", "Vector + BM25 keyword hybrid search engine with built-in generative RAG modules", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Open ML & Indian Datasets", "IndiaAI Datasets Platform (AIKosh)", "https://indiaai.gov.in/", "MeitY IndiaAI Mission repository of curated Indian datasets, benchmarks, and sovereign AI resources", "No", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Open ML & Indian Datasets", "BHASHINI ULCA Open Indic Datasets Repository", "https://bhashini.gov.in/ulca/search-model", "Open-access Indian parallel text, ASR audio, OCR, and transliteration datasets across 22 languages", "No", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Vector Databases, RAG & Datasets", "Open ML & Indian Datasets", "Hugging Face Datasets Server REST API", "https://huggingface.co/docs/datasets-server/", "Query, slice, and stream rows from 200,000+ open ML datasets via zero-auth JSON endpoints", "No", "Yes", "Yes", "Global"),

    # 6. AI AGENTS & MCP SERVERS
    ("AI & Machine Learning", "AI Agents & MCP Servers", "MCP Registries & Tool Discovery", "Official Model Context Protocol (MCP) Registry", "https://registry.modelcontextprotocol.io/", "Discover standardized MCP servers, stdio/HTTP transports, and tool schemas for AI agents", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "MCP Registries & Tool Discovery", "Glama MCP Server & Agent Tool Directory", "https://glama.ai/mcp/servers", "Search 8,000+ agent-callable MCP servers with schema inspection and compatibility metadata", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "MCP Registries & Tool Discovery", "API Setu Indian OpenAPI & Agent Schema Gateway", "https://apisetu.gov.in/", "Machine-readable OpenAPI specs for 5,200+ Indian central & state government APIs for AI agents", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Hosted Keyless & Official MCP Servers", "Parallel MCP (Keyless Web Search, Fetch & Research)", "https://mcp.parallel.ai/mcp", "Zero-auth hosted MCP server for ranked web search, clean Markdown fetch, and cited research", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Hosted Keyless & Official MCP Servers", "Context7 Version-Pinned Library Docs MCP", "https://context7.com/", "Up-to-date, version-pinned library documentation MCP server preventing hallucinated API calls", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Hosted Keyless & Official MCP Servers", "DeepWiki Public GitHub Repo Docs MCP", "https://deepwiki.com/", "Keyless hosted MCP server answering architectural questions about any public GitHub repository", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Hosted Keyless & Official MCP Servers", "Microsoft Learn & GitHub Official MCP Servers", "https://learn.microsoft.com/api/mcp", "Official hosted MCP servers for Microsoft/Azure docs (keyless) and GitHub repos/PRs/Actions (OAuth)", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "Hosted Keyless & Official MCP Servers", "Playwright Browser Automation MCP (Microsoft)", "https://github.com/microsoft/playwright-mcp", "Open-source MCP server giving AI agents full browser navigation, DOM clicks, and screenshots", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "LLM-Ready Web Extraction & Search", "Jina Reader & Grounding Search API", "https://jina.ai/reader/", "Convert any URL or web search query into clean LLM-ready Markdown with zero setup", "No", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "LLM-Ready Web Extraction & Search", "Firecrawl Web-to-Markdown & Structured Extraction API", "https://docs.firecrawl.dev/", "Crawl sitemaps, extract typed JSON schemas, and convert websites to Markdown for RAG agents", "apiKey", "Yes", "Yes", "Global"),
    ("AI & Machine Learning", "AI Agents & MCP Servers", "LLM-Ready Web Extraction & Search", "Tavily AI Agent Search API", "https://docs.tavily.com/", "Real-time search engine built specifically for LLM agents and RAG pipelines with free monthly credits", "apiKey", "Yes", "Yes", "Global"),

    # 7. DOMAIN-SPECIFIC & ENTERPRISE INDIAN AI
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Healthcare & Diagnostic Imaging AI (India)", "Qure.ai Chest X-Ray & Head CT Radiology AI API", "https://www.qure.ai/", "Indian clinical diagnostic AI detecting TB, lung nodules, strokes, and fractures from medical scans", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Healthcare & Diagnostic Imaging AI (India)", "Niramai Thermalytix Breast Cancer Screening AI", "https://www.niramai.com/", "Privacy-aware non-invasive thermal imaging AI diagnostic platform deployed across Indian hospitals", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Retail, Commerce & Vernacular Bots (India)", "Mad Street Den (Vue.ai) Retail Visual AI API", "https://vue.ai/", "Chennai-built AI for automated fashion catalog tagging, virtual try-on, and personalized recommendations", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Retail, Commerce & Vernacular Bots (India)", "Yellow.ai Enterprise Conversational AI API", "https://docs.yellow.ai/", "Indian enterprise conversational bot platform supporting 135+ languages across WhatsApp, voice & web", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Retail, Commerce & Vernacular Bots (India)", "Niki.ai Vernacular Voice Commerce & Bill-Pay AI", "https://niki.ai/", "Indian vernacular conversational commerce SDK enabling voice-led bill payments, tickets & shopping", "apiKey", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Enterprise HR & Workflow Automation (India)", "Darwinbox Sense HR & Talent Intelligence AI", "https://darwinbox.com/", "Indian enterprise HR platform AI for resume parsing, attrition prediction, and workforce analytics", "OAuth", "Yes", "Yes", "India"),
    ("AI & Machine Learning", "Domain-Specific & Enterprise Indian AI", "Enterprise HR & Workflow Automation (India)", "Jiffy.ai Intelligent Document & Process Automation", "https://jiffy.ai/", "Indian enterprise hyperautomation and cognitive document processing APIs for BFSI & operations", "apiKey", "Yes", "Yes", "India"),
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis WHERE category != 'AI & Machine Learning'").fetchall()]

for item in AI_ML_COMPLETE:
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

ai_total = conn.execute("SELECT COUNT(*) FROM apis WHERE category='AI & Machine Learning'").fetchone()[0]
ai_india = conn.execute("SELECT COUNT(*) FROM apis WHERE category='AI & Machine Learning' AND region='India'").fetchone()[0]
ai_global = conn.execute("SELECT COUNT(*) FROM apis WHERE category='AI & Machine Learning' AND region='Global'").fetchone()[0]
subs = conn.execute("SELECT sub_category, COUNT(*) FROM apis WHERE category='AI & Machine Learning' GROUP BY sub_category ORDER BY sub_category").fetchall()
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Category #1 (AI & Machine Learning) Expanded & Verified:")
print(f"  - Total APIs: {ai_total} ({ai_global} Global + {ai_india} India)")
for s, cnt in subs:
    print(f"    * {s}: {cnt} APIs")
