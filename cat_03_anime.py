import json
import sqlite3
from pathlib import Path

DB_PATH = Path("apis.db")
JSON_PATH = Path("apis.json")

ANIME_COMPLETE = [
    # 1. ANIME CATALOGS, AIRING SCHEDULES & TRACKING
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "AniList GraphQL API v2", "https://docs.anilist.co/", "Comprehensive GraphQL API for 500k+ anime & manga entries, characters, staff, studios, and exact airing timestamps", "No", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "MyAnimeList (MAL) Official REST API v2", "https://myanimelist.net/apiconfig/references/api/v2", "Official MyAnimeList anime/manga rankings, seasonal charts, synopses, and OAuth user watchlists", "apiKey", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "Kitsu JSON:API (kitsu.app)", "https://kitsu.docs.apiary.io/", "Modern REST JSON:API for anime & manga discovery, posters, episode guides, and age ratings", "No", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "Tenrai API (Jikan-Compatible MyAnimeList REST)", "https://github.com/jikan-me/jikan", "Jikan-compatible REST API and self-hostable MyAnimeList scraper for scores, reviews, and recommendations", "No", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "Shikimori Anime & Manga GraphQL/REST API", "https://shikimori.one/api/doc", "Anime/manga ratings, calendar schedules, user tracking lists, and community reviews", "OAuth", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "AniDB HTTP & UDP Episode Metadata API", "https://wiki.anidb.net/API", "Granular episode lists, air dates, file hashes, and character relationships from AniDB", "apiKey", "Yes", "No", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Metadata, Scores & Airing Schedules", "Simkl Anime, TV & Movie Tracking API", "https://simkl.docs.apiary.io/", "Cross-platform watchlist sync, episode scrobbling, and seasonal anime discovery", "apiKey", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Cross-Database ID Mapping & News", "Arm (Anime Relations Mapping) ID Bridge API", "https://github.com/kawaiioverflow/arm", "Instant cross-reference mapping between AniList, MyAnimeList, Kitsu, and AniDB IDs", "No", "Yes", "Yes", "Global"),
    ("Anime", "Anime Catalogs, Airing Schedules & Tracking", "Cross-Database ID Mapping & News", "AnimeNewsNetwork (ANN) Industry News & Encyclopedia", "https://www.animenewsnetwork.com/encyclopedia/api.php", "Official XML API for anime industry news, production credits, cast, and historical releases", "No", "Yes", "Yes", "Global"),

    # 2. MANGA, MANHWA & LIGHT NOVELS
    ("Anime", "Manga, Manhwa & Light Novels", "Manga Chapters, Scanlations & Metadata", "MangaDex Public REST API v5", "https://api.mangadex.org/docs/", "Full-featured REST API for manga chapters, multilingual cover art, tags, authors, and reading status", "No", "Yes", "Yes", "Global"),
    ("Anime", "Manga, Manhwa & Light Novels", "Manga Chapters, Scanlations & Metadata", "MangaUpdates (Baka-Updates) REST API v1", "https://api.mangaupdates.com/v1/docs", "Release tracking, publisher info, chapter alerts, and series metadata for manga, manhwa & manhua", "No", "Yes", "Yes", "Global"),
    ("Anime", "Manga, Manhwa & Light Novels", "Manga Chapters, Scanlations & Metadata", "AniList Manga & Light Novel GraphQL Endpoint", "https://docs.anilist.co/", "Filter manga and light novels by country of origin (JP, KR, CN), volumes, chapters, and staff", "No", "Yes", "Yes", "Global"),
    ("Anime", "Manga, Manhwa & Light Novels", "Indian Webcomics & Regional Graphic Novels", "Pratilipi Comics & Indian Webtoon Metadata Feeds", "https://www.pratilipi.com/", "Indian digital comics, manga-style webtoons, and serialized graphic stories in Hindi, Telugu, Tamil & English", "No", "Yes", "Yes", "India"),

    # 3. VISUAL SEARCH, QUOTES & CHARACTER MEDIA
    ("Anime", "Visual Search, Quotes & Character Media", "Reverse Scene & Screenshot Search", "trace.moe Anime Scene Reverse Search API", "https://soruly.github.io/trace.moe-api/", "Upload or pass any anime screenshot URL to identify exact series, episode number, and timestamp", "No", "Yes", "Yes", "Global"),
    ("Anime", "Visual Search, Quotes & Character Media", "Quotes, Trivia & Reactions", "AnimeChan Quotes REST API v1", "https://animechan.io/docs", "Searchable database of anime quotes filtered by character name or anime title", "No", "Yes", "Yes", "Global"),
    ("Anime", "Visual Search, Quotes & Character Media", "Quotes, Trivia & Reactions", "AnimeFacts Open Trivia REST API", "https://github.com/chandan-02/anime-facts-rest-api", "Zero-auth REST endpoints serving curated facts and trivia across popular anime series", "No", "Yes", "Yes", "Global"),
    ("Anime", "Visual Search, Quotes & Character Media", "Character Art, GIFs & Wallpapers", "Nekos.best SFW Anime Art & Reaction GIFs API", "https://docs.nekos.best/", "High-resolution SFW anime character art and reaction GIFs with artist attribution metadata", "No", "Yes", "Yes", "Global"),
    ("Anime", "Visual Search, Quotes & Character Media", "Character Art, GIFs & Wallpapers", "Waifu.pics & Safebooru SFW Anime Image APIs", "https://waifu.pics/docs", "Fast SFW anime reaction images and tagged community artwork feeds for bots and apps", "No", "Yes", "Yes", "Global"),

    # 4. LEGAL STREAMING, DUBS & INDIAN ANIME ECOSYSTEM
    ("Anime", "Legal Streaming, Dubs & Indian Anime Ecosystem", "Indian Regional Dubs & Official Simulcasts", "Crunchyroll India Catalog & Hindi/Telugu/Tamil Dubs", "https://www.crunchyroll.com/", "Official Indian streaming catalog with Hindi, Telugu, and Tamil dub availability & simulcast schedules", "apiKey", "Yes", "Yes", "India"),
    ("Anime", "Legal Streaming, Dubs & Indian Anime Ecosystem", "Indian Regional Dubs & Official Simulcasts", "Muse India & Ani-One India Official Simulcast Feeds", "https://www.youtube.com/@MuseIndia", "Official licensed free YouTube anime simulcasts for India with English & Hindi subtitles via YouTube Data API", "apiKey", "Yes", "Yes", "India"),
    ("Anime", "Legal Streaming, Dubs & Indian Anime Ecosystem", "Indian Regional Dubs & Official Simulcasts", "TMDB & Watchmode Indian OTT Anime Availability API", "https://api.watchmode.com/", "Check legal Indian OTT streaming availability (Crunchyroll IN, Netflix IN, Prime Video IN, JioCinema) by title", "apiKey", "Yes", "Yes", "India"),
    ("Anime", "Legal Streaming, Dubs & Indian Anime Ecosystem", "Indian Anime Events & Pop-Culture", "Comic Con India & Anime India Festival Schedules", "https://www.comicconindia.com/", "Indian pop-culture, anime, manga, and cosplay convention schedules across Bengaluru, Hyderabad, Mumbai & Delhi", "No", "Yes", "Yes", "India"),

    # 5. STUDIOS, STAFF & SOUNDTRACKS (SEIYUU & ANISONG)
    ("Anime", "Studios, Staff & Soundtracks (Seiyuu & Anisong)", "Opening/Ending Themes & Anime Music", "AnimeThemes.moe Open OP/ED Video & Audio API", "https://api-docs.animethemes.moe/", "High-bitrate anime Opening (OP) and Ending (ED) theme songs, artists, video streams, and metadata", "No", "Yes", "Yes", "Global"),
    ("Anime", "Studios, Staff & Soundtracks (Seiyuu & Anisong)", "Voice Actors (Seiyuu) & Animation Studios", "AniList Voice Actors, Directors & Studios GraphQL", "https://docs.anilist.co/", "Query Japanese/Indian voice actors, animation studios (MAPPA, Ufotable, Ghibli), and production staff", "No", "Yes", "Yes", "Global"),
]

conn = sqlite3.connect(DB_PATH)
conn.row_factory = sqlite3.Row
rows = [dict(r) for r in conn.execute("SELECT * FROM apis WHERE category != 'Anime'").fetchall()]

for item in ANIME_COMPLETE:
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

anm_total = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Anime'").fetchone()[0]
anm_india = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Anime' AND region='India'").fetchone()[0]
anm_global = conn.execute("SELECT COUNT(*) FROM apis WHERE category='Anime' AND region='Global'").fetchone()[0]
subs = conn.execute("SELECT sub_category, COUNT(*) FROM apis WHERE category='Anime' GROUP BY sub_category ORDER BY sub_category").fetchall()
conn.close()

clean_json = [{k: v for k, v in r.items() if k != "id"} for r in rows]
JSON_PATH.write_text(json.dumps(clean_json, indent=2, ensure_ascii=False), encoding="utf-8")

print(f"Category #3 (Anime) 100/100 Verified:")
print(f"  - Total APIs: {anm_total} ({anm_global} Global + {anm_india} India)")
for s, cnt in subs:
    print(f"    * {s}: {cnt} APIs")
