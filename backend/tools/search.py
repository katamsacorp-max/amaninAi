"""Web search via SearXNG (optional)."""
import os
import httpx
from backend.env import OFFLINE_MODE

SEARXNG_URL = os.getenv("SEARXNG_URL", "http://searxng:8080")


async def web_search(query: str, limit: int = 5) -> str:
    """Search the web via SearXNG. Returns formatted results."""
    if OFFLINE_MODE:
        return "🔒 Mode offline — web search dinonaktifkan."

    if not SEARXNG_URL:
        return "⚠️ SearXNG belum dikonfigurasi. Tambahkan ke docker-compose dengan profil 'search'."

    try:
        async with httpx.AsyncClient(timeout=10) as client:
            resp = await client.get(
                f"{SEARXNG_URL}/search",
                params={"q": query, "format": "json", "categories": "general"},
            )
            resp.raise_for_status()
            data = resp.json()

            results = data.get("results", [])[:limit]
            if not results:
                return f"🔍 Tidak ada hasil untuk \"{query}\"."

            lines = [f"🔍 Hasil pencarian: **{query}**\n"]
            for i, r in enumerate(results, 1):
                title = r.get("title", "Tanpa judul")
                url = r.get("url", "")
                snippet = (r.get("content", "") or r.get("snippet", ""))[:300]
                lines.append(f"{i}. **{title}**\n   {snippet}\n   {url}\n")

            return "\n".join(lines)

    except httpx.ConnectError:
        return "⚠️ Gagal konek ke SearXNG. Pastikan service berjalan."
    except Exception as e:
        return f"⚠️ Gagal mencari: {e}"


async def search_and_summarize(query: str, llm_generate=None) -> str:
    """Search web + optionally summarize with LLM."""
    results = await web_search(query)
    if llm_generate and not results.startswith("🔒") and not results.startswith("⚠️"):
        summary_prompt = f"Ringkas hasil pencarian berikut dalam Bahasa Indonesia:\n\n{results}\n\nRingkasan:"
        try:
            summary = await llm_generate(summary_prompt)
            return f"{summary}\n\n---\n{results}"
        except Exception:
            pass
    return results
