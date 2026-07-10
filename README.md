# 🛡️ AmaninAI

> **"Lokal AI Asisten Kamu"**  
> AI Executive Assistant — delegasikan tugas harian ke AI, selesai dalam detik.

---

## Apa Ini?

AmaninAI adalah AI assistant yang **benar-benar mengerjakan**, bukan cuma menjawab.  
Kamu ketik perintah natural → AI eksekusi → hasil dalam detik.

```
"Laporan penjualan Victor hari ini"     → 📊 Laporan langsung jadi
"Stok pulpen Pena Lucu habis? Bikinin PO" → 📦 Cek stok + draft PO
"Piutang jatuh tempo minggu ini"         → 💰 List + opsi kirim tagihan
```

---

## Kenapa AmaninAI?

| | AmaninAI | ChatGPT / AI biasa |
|---|---|---|
| **Data** | 🔐 100% di server kamu | ☁️ Dikirim ke cloud |
| **Bisnis** | 🔗 Terhubung ke ERP kamu | ❌ Gak tahu bisnismu |
| **Aksi** | ⚡ Langsung eksekusi | 💬 Cuma jawab doang |
| **Harga** | 🆓 Gratis & open source | 💰 Berlangganan |
| **Tim** | 👥 1 grup, 1 kantor | 👤 Personal |

---

## Quick Start

```bash
# 1. Clone
cd /opt/data/Projects/amaninai

# 2. Setup
cp .env.example .env
nano .env   # isi ERP URL, Ollama URL, SECRET_KEY

# 3. Run
docker compose up -d --build

# 4. Buka
# http://localhost:8000
```

---

## Yang Udah Ada

| File | Isi |
|---|---|
| `PRD-v1.md` | Product Requirements Document lengkap |
| `docs/USER-GUIDE.md` | Panduan pemakaian sehari-hari |
| `docs/DEPLOY.md` | Panduan deploy untuk admin |

---

## Target User

- 👔 C-Level / Manager / Pemilik Bisnis
- 👥 3-10 orang dalam 1 kantor
- ⏱️ Butuh kecepatan — detik, bukan menit
- 🔐 Peduli keamanan data

---

## Tech Stack

- **Backend**: Python / FastAPI
- **AI**: Ollama (lokal) + OpenAI-compatible (opsional)
- **Database**: SQLite
- **Auth**: JWT
- **Deploy**: Docker

---

## License

AGPL-3.0 — bebas pakai, bebas modifikasi, wajib share balik.

---

## Referensi

AmaninAI lahir dari studi mendalam dua project AI self-hosted:
- [Open WebUI](https://github.com/open-webui/open-webui) — chat platform (Svelte 5 + FastAPI)
- [Odysseus](https://github.com/pewdiepie-archdaemon/odysseus) — AI workspace (Vanilla JS + FastAPI)

---

> Dibuat dengan ❤️ oleh Katamsacorp | Malam 10 Juli 2026
