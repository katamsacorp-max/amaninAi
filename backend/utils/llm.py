"""AmaninAI — LLM client via Atlas Cloud (OpenAI-compatible API)."""
import os
import json
import httpx
from typing import AsyncIterator, Optional

ATLAS_BASE_URL = os.getenv("ATLASCLOUD_BASE_URL", "https://api.atlascloud.ai/v1")
ATLAS_API_KEY = os.getenv("ATLASCLOUD_API_KEY", "")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "openai/gpt-5.5")


def _headers() -> dict:
    return {
        "Authorization": f"Bearer {ATLAS_API_KEY}",
        "Content-Type": "application/json",
    }


async def chat_completion(
    messages: list[dict],
    model: str = DEFAULT_MODEL,
    tools: Optional[list[dict]] = None,
    temperature: float = 0.7,
    max_tokens: int = 4096,
    stream: bool = False,
) -> dict:
    """Non-streaming chat completion via Atlas Cloud."""
    body = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
    }
    if tools:
        body["tools"] = tools
        body["tool_choice"] = "auto"

    async with httpx.AsyncClient(timeout=120) as client:
        resp = await client.post(
            f"{ATLAS_BASE_URL}/chat/completions",
            headers=_headers(),
            json=body,
        )
        resp.raise_for_status()
        return resp.json()


async def chat_completion_stream(
    messages: list[dict],
    model: str = DEFAULT_MODEL,
    tools: Optional[list[dict]] = None,
    temperature: float = 0.7,
    max_tokens: int = 4096,
) -> AsyncIterator[dict]:
    """Streaming chat completion via Atlas Cloud. Yields delta dicts."""
    body = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": True,
    }
    if tools:
        body["tools"] = tools
        body["tool_choice"] = "auto"

    async with httpx.AsyncClient(timeout=180) as client:
        async with client.stream(
            "POST",
            f"{ATLAS_BASE_URL}/chat/completions",
            headers=_headers(),
            json=body,
        ) as resp:
            resp.raise_for_status()
            async for line in resp.aiter_lines():
                if line.startswith("data: "):
                    data = line[6:].strip()
                    if data == "[DONE]":
                        break
                    try:
                        yield json.loads(data)
                    except json.JSONDecodeError:
                        continue


def build_system_prompt(org_name: str, tools: list[dict]) -> str:
    """Build system prompt with available tools for the LLM."""
    tool_descriptions = "\n".join(
        f"- **{t['function']['name']}**: {t['function']['description']}"
        for t in tools
    )
    return f"""Kamu adalah AmaninAI, asisten AI untuk organisasi "{org_name}".
Kamu membantu user dengan tugas-tugas bisnis sehari-hari.

ATURAN PENTING:
1. Selalu jawab dalam Bahasa Indonesia yang ramah dan profesional.
2. Kalau user minta laporan, cek stok, atau buat PO — PASTIKAN pakai tools yang tersedia. JANGAN mengarang data.
3. Kalau tidak ada tool yang cocok, jelaskan dengan jujur dan tawarkan alternatif.
4. Format respons pakai Markdown supaya rapi.
5. Untuk data angka, tampilkan dalam format yang mudah dibaca (pakai Rp, titik, dsb).

TOOLS YANG TERSEDIA:
{tool_descriptions}
"""


def get_available_tools() -> list[dict]:
    """Return OpenAI-format tool definitions for all available tools."""
    return [
        {
            "type": "function",
            "function": {
                "name": "generate_laporan_penjualan",
                "description": "Generate laporan penjualan untuk entitas tertentu dalam periode waktu tertentu. Gunakan saat user minta laporan penjualan, omset, atau transaksi.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "entity": {
                            "type": "string",
                            "description": "Nama entitas/toko, contoh: 'Victor Computer', 'Pena Lucu', atau 'semua'",
                        },
                        "periode": {
                            "type": "string",
                            "description": "Periode laporan: 'hari ini', 'minggu ini', 'bulan ini', 'kemarin', 'minggu lalu', atau tanggal spesifik",
                        },
                    },
                    "required": ["entity", "periode"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "cek_stok",
                "description": "Cek stok barang di inventory. Gunakan saat user tanya stok, ketersediaan, atau barang yang hampir habis.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "produk": {
                            "type": "string",
                            "description": "Nama produk yang mau dicek, contoh: 'pulpen', 'laptop', atau 'semua'",
                        },
                        "lokasi": {
                            "type": "string",
                            "description": "Lokasi/toko, contoh: 'Pena Lucu', 'Victor Computer', atau 'semua'",
                        },
                    },
                    "required": ["produk"],
                },
            },
        },
        {
            "type": "function",
            "function": {
                "name": "buat_po",
                "description": "Buat draft Purchase Order (PO) untuk supplier. Gunakan saat user minta bikinin PO, pesan barang, atau order ke supplier.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "supplier": {
                            "type": "string",
                            "description": "Nama supplier/vendor",
                        },
                        "items": {
                            "type": "string",
                            "description": "Daftar barang yang dipesan, format: 'nama barang:jumlah', pisahkan dengan koma. Contoh: 'Pulpen Biru:200, Pulpen Merah:100'",
                        },
                        "catatan": {
                            "type": "string",
                            "description": "Catatan tambahan untuk PO (opsional)",
                        },
                    },
                    "required": ["supplier", "items"],
                },
            },
        },
    ]
