# 🛡️ AmaninAI — Product Requirements Document v1

> **"Lokal AI Asisten Kamu"**  
> AI Executive Assistant untuk Manager & C-Level. Delegasikan tugas harian ke AI, selesai dalam hitungan detik.

---

## 📋 Daftar Isi

1. [Visi & Misi](#1-visi--misi)
2. [Target User](#2-target-user)
3. [Problem & Solution](#3-problem--solution)
4. [Arsitektur Sistem](#4-arsitektur-sistem)
5. [Fitur MVP](#5-fitur-mvp)
6. [Tech Stack](#6-tech-stack)
7. [Security Blueprint](#7-security-blueprint)
8. [Struktur Folder](#8-struktur-folder)
9. [Cara Pakai (User Guide)](#9-cara-pakai-user-guide)
10. [Roadmap](#10-roadmap)

---

## 1. Visi & Misi

### Visi
Menjadi AI assistant lokal pertama di Indonesia yang **benar-benar mengerjakan**, bukan cuma menjawab.

### Misi
- 🚀 Bikin manager gak perlu buka 5 aplikasi berbeda buat 1 tugas
- ⚡ Eksekusi perintah natural language dalam hitungan detik
- 🔐 100% data di server sendiri — gak ada yang bocor ke cloud
- 🇮🇩 Dibangun dari Indonesia, untuk bisnis Indonesia

### Siapa "Amanin"?
**"Amanin"** = amankan dalam bahasa sehari-hari. AI ini mengamankan data kamu (lokal), mengamankan waktu kamu (cepat), dan mengamankan bisnis kamu (terintegrasi).

---

## 2. Target User

| Persona | Jabatan | Kebutuhan Utama |
|---|---|---|
| **Mas Noor** | CEO/Owner | Overview 3 cabang, laporan cepat, ambil keputusan |
| **Bu Gina** | Finance Manager | Cek piutang, bikin invoice, kirim tagihan |
| **Pak Doni** | Operations Manager | Stok barang, PO otomatis, cek supplier |
| **Manager lain** | Dept Head | Laporan, scheduling, delegasi tugas |

### User Profile
- 🧠 Tech-savvy minimal (bisa pakai smartphone)
- ⏱️ **Gak punya waktu** buka-buka dashboard satu per satu
- 🗣️ Lebih nyaman **ngomong/ketik perintah** daripada klik-klik menu
- 👥 3-10 orang dalam 1 kantor
- 🏢 1 organisasi = 1 instance AmaninAI

---

## 3. Problem & Solution

### Problem
```
Manager hari ini:
1. Buka dashboard Victor Computer → catat penjualan
2. Buka dashboard Pena Lucu → catat penjualan
3. Buka dashboard Delta Computer → catat penjualan
4. Buka Excel → kompilasi → bikin laporan
5. Buka email → kirim ke owner
⏱️ Waktu: 15-30 menit, setiap hari.
```

### Solution — AmaninAI
```
Manager besok:
1. Ketik: "Laporan penjualan hari ini 3 cabang, kirim ke Mas Noor"
⏱️ Waktu: 5 detik. Selesai.
```

---

## 4. Arsitektur Sistem

```
┌─────────────────────────────────────────────────────────────┐
│                     AMANINAI ARCHITECTURE                     │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  BROWSER (PWA)                                        │   │
│  │  amaninai.local:8000                                  │   │
│  └──────────────────┬───────────────────────────────────┘   │
│                     │ REST API + SSE (streaming)             │
│                     ▼                                        │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  BACKEND — FastAPI (:8000)                            │   │
│  │                                                       │   │
│  │  ┌──────────┐  ┌──────────┐  ┌──────────────────┐   │   │
│  │  │ Auth     │  │ Chat     │  │ Tools Executor   │   │   │
│  │  │ (JWT)    │  │ Router   │  │ • report_gen     │   │   │
│  │  │          │  │          │  │ • po_creator     │   │   │
│  │  └──────────┘  └──────────┘  │ • stock_check    │   │   │
│  │                               │ • email_sender   │   │   │
│  │  ┌──────────┐  ┌──────────┐  │ • scheduler      │   │   │
│  │  │ Group    │  │ ERP      │  └──────────────────┘   │   │
│  │  │ Manager  │  │ Connector│                          │   │
│  │  └──────────┘  └──────────┘                          │   │
│  │                                                       │   │
│  │  DATABASE: SQLite (/app/data/amaninai.db)             │   │
│  └──────────────────┬───────────────────────────────────┘   │
│                     │                                        │
│         ┌───────────┼───────────┐                            │
│         ▼           ▼           ▼                            │
│  ┌──────────┐ ┌──────────┐ ┌──────────┐                     │
│  │ Ollama   │ │ OpenAI   │ │ ERP APIs │                     │
│  │ (lokal)  │ │ (opsional│ │ Katamsa  │                     │
│  │ :11434   │ │  cloud)  │ │ Core     │                     │
│  └──────────┘ └──────────┘ └──────────┘                     │
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### Alur Utama

```
User Input (natural language)
    │
    ▼
Intent Detection (LLM)
    │
    ├── "laporan penjualan" → tool: report_generator
    ├── "cek stok"          → tool: stock_checker
    ├── "bikin PO"          → tool: po_creator
    ├── "kirim email"       → tool: email_sender
    └── "jadwalkan meeting" → tool: scheduler
    │
    ▼
Tool Executor → Query ERP/DB → Format hasil
    │
    ▼
LLM menyusun respons natural
    │
    ▼
User lihat hasil (bisa ACCEPT draft / minta revisi)
```

---

## 5. Fitur MVP

### 5.1 Chat Dasar
- ✅ Kirim pesan natural language
- ✅ Streaming respons (kata per kata)
- ✅ History chat (per user)
- ✅ Multi-model (ganti-ganti model LLM)

### 5.2 Grup & User
- ✅ 1 organisasi = 1 instance
- ✅ 1 grup "Tim Inti" (semua user)
- ✅ Login JWT (email + password)
- ✅ Gak perlu RBAC kompleks — semua setara

### 5.3 Tools — "Yang Bikin AmaninAI Istimewa"

| Tool | Fungsi | Contoh Perintah |
|---|---|---|
| **Laporan Penjualan** | Generate laporan dari ERP | "Laporan penjualan Victor hari ini" |
| **Cek Stok** | Query inventory real-time | "Stok pulpen Pena Lucu tinggal berapa?" |
| **Buat PO** | Generate draft Purchase Order | "Bikinin PO pulpen 500 biji ke supplier ABC" |
| **Cek Piutang** | List piutang jatuh tempo | "Piutang yang jatuh tempo minggu ini" |
| **Kirim Email** | Draft & kirim email | "Kirim tagihan ke customer XYZ" |
| **Jadwalkan** | Buat event/task | "Ingetin meeting supplier besok jam 10" |

### 5.4 ERP Connector
- ✅ Koneksi ke KatamsaCore API (:8107)
- ✅ Auto-detect endpoint dari config
- ✅ Gagal koneksi → error jelas, bukan crash

### 5.5 Human-in-the-Loop
- ✅ Draft dulu, jangan langsung eksekusi
- ✅ User klik ACCEPT → baru jalan
- ✅ User bisa minta REVISI → AI perbaiki

---

## 6. Tech Stack

| Layer | Tech | Alasan |
|---|---|---|
| **Backend** | Python 3.11+ / FastAPI | Cepat, async, banyak contoh (OWUI, Odysseus) |
| **Database** | SQLite (via SQLAlchemy) | Simpel, gak perlu server terpisah |
| **LLM** | Ollama (default) | Lokal, gratis, banyak model |
| **LLM Fallback** | OpenAI-compatible API | Buat yang mau pakai cloud |
| **Auth** | JWT (PyJWT) | Standard, ringan |
| **Frontend** | TBD — mulai dengan HTML sederhana | Fokus backend dulu |
| **Deployment** | Docker + docker-compose | 1 perintah langsung jalan |
| **OS Target** | Linux (CasaOS compatible) | Infra existing Mas Noor |

---

## 7. Security Blueprint

```
╔══════════════════════════════════════════════════════════╗
║           🔐 AMANINAI SECURITY — DEFAULT AMAN            ║
╠══════════════════════════════════════════════════════════╣
║                                                          ║
║  📡 TELEMETRY        → ❌ NONE                           ║
║  📊 ANALYTICS        → 💾 LOCAL ONLY                    ║
║  🔄 VERSION CHECK    → 👆 ON-DEMAND (user klik)          ║
║  📞 PHONE-HOME       → ❌ NONE                           ║
║  🐛 ERROR REPORT     → ✅ ON, anonim, sanitized          ║
║  📋 LICENSE          → 🔓 AGPL-3.0                      ║
║  🔑 AUTH             → JWT + password hash (bcrypt)      ║
║  🌐 OFFLINE MODE     → ✅ DEFAULT                       ║
║  🔌 ERP CONNECT      → Internal network only (.20.x)     ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

### Data yang TIDAK PERNAH dikirim keluar:
- ❌ Isi chat/percakapan
- ❌ API keys
- ❌ Data user (nama, email)
- ❌ Data bisnis (penjualan, stok, customer)
- ❌ IP address / hostname

---

## 8. Struktur Folder

```
/opt/data/Projects/amaninai/
│
├── PRD-v1.md                     ← 📋 Dokumen ini
├── README.md                     ← Panduan singkat
├── docker-compose.yml            ← 1 perintah deploy
├── Dockerfile                    ← Build image
├── .env.example                  ← Template environment
├── pyproject.toml                ← Python project config
│
├── backend/
│   ├── main.py                   ← Entry point FastAPI
│   ├── config.py                 ← Semua konfigurasi
│   ├── env.py                    ← Environment loader
│   │
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── auth.py               ← Login/register/JWT
│   │   ├── chat.py               ← Chat endpoint + streaming
│   │   ├── tools.py              ← Tool definitions & executor
│   │   └── group.py              ← Grup management
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py               ← User model
│   │   ├── chat.py               ← Chat history model
│   │   └── group.py              ← Group model
│   │
│   ├── tools/
│   │   ├── __init__.py
│   │   ├── report_generator.py   ← Laporan penjualan
│   │   ├── stock_checker.py      ← Cek stok
│   │   ├── po_creator.py         ← Bikin PO
│   │   ├── email_sender.py       ← Kirim email
│   │   └── erp_connector.py      ← Koneksi ke KatamsaCore
│   │
│   ├── utils/
│   │   ├── __init__.py
│   │   ├── auth.py               ← JWT helpers
│   │   ├── ollama.py             ← Ollama client
│   │   └── security.py           ← Sanitizer, rate limit
│   │
│   └── data/                     ← SQLite DB (gitignored)
│
├── frontend/                     ← TBD (fokus backend dulu)
│
├── docker/
│   └── entrypoint.sh             ← Startup script
│
└── docs/
    ├── USER-GUIDE.md             ← Panduan user
    └── DEPLOY.md                 ← Panduan deploy
```

---

## 9. Cara Pakai (User Guide)

### Setup (Admin — 1x aja)

```bash
# 1. Clone / copy folder
cd /opt/data/Projects/amaninai

# 2. Setup environment
cp .env.example .env
# Isi .env:
#   ERP_BASE_URL=http://192.168.20.101:8107
#   OLLAMA_BASE_URL=http://192.168.20.101:11434
#   SECRET_KEY=randomstring

# 3. Jalankan
docker compose up -d --build

# 4. Buka browser
# http://192.168.20.101:8000
```

### Registrasi User (1x per orang)

```
1. Buka http://[ip-server]:8000
2. Klik "Daftar"
3. Isi: Nama, Email, Password
4. Admin approve → user bisa login
5. Semua user otomatis masuk grup "Tim Inti"
```

### Pemakaian Sehari-hari

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║  CONTOH 1: Laporan Penjualan                             ║
║                                                          ║
║  Kamu: "Laporan penjualan Victor Computer hari ini"     ║
║                                                          ║
║  AI:   📊 Laporan Penjualan Victor Computer              ║
║        Tanggal: 10 Juli 2026                             ║
║        ┌──────────────────────────────────┐             ║
║        │ Total Transaksi : 15              │             ║
║        │ Total Penjualan : Rp 12.500.000   │             ║
║        │ Rata-rata       : Rp 833.333      │             ║
║        │                                  │             ║
║        │ Top Produk:                      │             ║
║        │ 1. Laptop ASUS - Rp 4.500.000    │             ║
║        │ 2. Monitor LG - Rp 3.200.000     │             ║
║        │ 3. SSD 1TB   - Rp 2.800.000      │             ║
║        └──────────────────────────────────┘             ║
║        [Kirim ke Email] [Download PDF]                   ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║  CONTOH 2: Cek Stok + Bikin PO                          ║
║                                                          ║
║  Kamu: "Stok pulpen di Pena Lucu habis gak?             ║
║         Kalau kurang bikinin PO"                         ║
║                                                          ║
║  AI:   📦 Stok Pulpen — Pena Lucu                        ║
║        ┌────────────────────────────┐                   ║
║        │ Pulpen Biru    : 23 pcs ⚠️ │                   ║
║        │  (Minimal stok : 100 pcs)  │                   ║
║        │ Pulpen Hitam   : 156 pcs ✅│                   ║
║        │ Pulpen Merah   : 89 pcs ⚠️ │                   ║
║        └────────────────────────────┘                   ║
║                                                          ║
║        📝 Draft PO:                                      ║
║        ┌────────────────────────────┐                   ║
║        │ Supplier: PT ABC Stationery│                   ║
║        │ Pulpen Biru  : 200 pcs     │                   ║
║        │ Pulpen Merah : 100 pcs     │                   ║
║        │ Total        : Rp 750.000  │                   ║
║        └────────────────────────────┘                   ║
║                                                          ║
║        [✅ ACCEPT — Kirim ke ERP]  [✏️ REVISI]          ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║  CONTOH 3: Cek Piutang                                   ║
║                                                          ║
║  Kamu: "Piutang yang jatuh tempo minggu ini"             ║
║                                                          ║
║  AI:   💰 Piutang Jatuh Tempo — 7-14 Juli 2026          ║
║        ┌───────────────────────────────────────┐        ║
║        │ PT Maju Jaya    Rp 5.000.000  10 Jul  │        ║
║        │ CV Sumber Rejeki Rp 2.500.000  12 Jul  │        ║
║        │ Toko ABC        Rp 1.200.000  14 Jul  │        ║
║        │                              │        ║
║        │ TOTAL:           Rp 8.700.000          │        ║
║        └───────────────────────────────────────┘        ║
║                                                          ║
║        Mau kirim email tagihan ke semua?                 ║
║        [📧 Kirim Semua]  [📧 Pilih]  [❌ Skip]          ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝
```

### Tips Pemakaian

| Buat Manager Baru | Tips |
|---|---|
| 🗣️ **Langsung to the point** | "Laporan penjualan Victor hari ini" — gak perlu basa-basi |
| 🔢 **Sebut angka** | "3 hari terakhir", "5 produk teratas" |
| 🎯 **Satu perintah, satu tugas** | Jangan gabung 5 pertanyaan dalam 1 chat |
| ✏️ **Minta revisi bebas** | "Tambahin grafik", "Kirim ke email Bu Gina", "Bandingin sama kemarin" |
| 📱 **Akses dari HP** | Buka browser HP, alamat sama — udah mobile-friendly |

---

## 10. Roadmap

### Fase 1 — MVP (2-4 minggu)
- [x] PRD & struktur project
- [ ] Backend: FastAPI + SQLite + JWT auth
- [ ] Chat dasar dengan Ollama
- [ ] 3 tools: laporan, cek stok, PO
- [ ] ERP connector ke KatamsaCore
- [ ] Frontend HTML simpel
- [ ] Docker deploy

### Fase 2 — Polish (2 minggu)
- [ ] 3 tools tambahan: piutang, email, scheduler
- [ ] Human-in-the-loop (draft → ACCEPT)
- [ ] Grup management UI
- [ ] Error report system
- [ ] User onboarding (wizard singkat)

### Fase 3 — Production (1 bulan)
- [ ] Frontend proper (Svelte/HTMX — TBD)
- [ ] Backup/restore
- [ ] Monitoring & health check
- [ ] Performance optimization
- [ ] Dokumentasi lengkap

---

## 📝 Catatan

- **Nama project**: AmaninAI
- **Tagline**: "Lokal AI Asisten Kamu"
- **License**: AGPL-3.0
- **Referensi**: Open WebUI (chat platform), Odysseus (workspace), Hermes Agent (vanilla JS)
- **Target deploy**: CasaOS Docker di .101
- **Dibuat**: 10 Juli 2026 — sesi deep dive Mas Noor + Pak Bos

---

> **"Gak ada yang gak bisa — semua bisa dipelajari."** — Pak Bos
