# 🛡️ AmaninAI — Product Requirements Document v1

> **"Lokal AI Asisten Kamu"**  
> AI assistant lokal untuk semua organisasi Indonesia. Dari Puskesmas sampai Kantor Desa, dari Sekolah sampai UKM. Satu perintah, selesai dalam detik.

---

## 📋 Daftar Isi

1. [Visi & Misi](#1-visi--misi)
2. [Target User](#2-target-user)
3. [Problem & Solution](#3-problem--solution)
4. [Setup Wizard & Template Organisasi](#4-setup-wizard--template-organisasi)
5. [Arsitektur Sistem](#5-arsitektur-sistem)
6. [Fitur MVP](#6-fitur-mvp)
7. [Tech Stack](#7-tech-stack)
8. [Distribusi & Instalasi](#8-distribusi--instalasi)
9. [Security Blueprint](#9-security-blueprint)
10. [Struktur Folder](#10-struktur-folder)
11. [Spesifikasi Teknis — Backend](#11-spesifikasi-teknis--backend)
12. [Spesifikasi Teknis — Frontend](#12-spesifikasi-teknis--frontend)
13. [Roadmap](#13-roadmap)

---

## 1. Visi & Misi

### Visi
Menjadi AI assistant lokal Indonesia yang **benar-benar mengerjakan**, bukan cuma menjawab — bisa dipakai oleh semua jenis organisasi tanpa perlu keahlian teknis.

### Misi
- 🚀 Satu perintah natural language, selesai dalam detik — tanpa buka banyak aplikasi
- ⚡ Setup 30 detik via 1-click installer — gak perlu sysadmin
- 🔐 100% data di server sendiri — gak ada yang bocor ke cloud
- 🇮🇩 Dibangun dari Indonesia, untuk semua organisasi Indonesia
- 🏥🏫🏛️🏢 Bukan cuma bisnis — Puskesmas, Sekolah, Dinas, UKM semua bisa

### Siapa "Amanin"?
**"Amanin"** = amankan dalam bahasa sehari-hari. AI ini mengamankan data kamu (lokal), mengamankan waktu kamu (cepat), dan mengamankan organisasi kamu (terintegrasi).

---

## 2. Target User

### Bukan Cuma Bisnis — Semua Organisasi Indonesia

| Sektor | Contoh Organisasi | Kebutuhan Utama |
|---|---|---|
| 🏢 **Bisnis / UKM** | PT, CV, toko, warung | Laporan penjualan, stok, PO, piutang, invoice |
| 🏥 **Kesehatan** | Puskesmas, klinik, RS kecil | Rekam medis, antrian, stok obat, rujukan, laporan |
| 🏫 **Pendidikan** | Sekolah, kampus, kursus | Jadwal, absensi, nilai, raport, surat, pengumuman |
| 🏛️ **Pemerintah** | Dinas, kantor desa, kecamatan | Surat menyurat, disposisi, arsip, laporan kinerja |
| 🎛️ **Custom** | Organisasi apa pun | Bisa pilih sendiri tools yang dibutuhkan |

### User Profile
- 🧠 Tech-savvy minimal (bisa pakai smartphone)
- ⏱️ **Gak punya waktu** buka-buka dashboard / aplikasi satu per satu
- 🗣️ Lebih nyaman **ngomong/ketik perintah** daripada klik-klik menu
- 👥 3-15 orang dalam 1 organisasi
- 🏢 1 organisasi = 1 instance AmaninAI

---

## 3. Problem & Solution

### Problem — Semua Sektor Sama
```
Staff TU / Admin hari ini:
1. Buka aplikasi A → cek data
2. Buka aplikasi B → cek data
3. Buka Excel → kompilasi → bikin laporan
4. Print / kirim email / WA
⏱️ Waktu: 15-60 menit, berulang setiap hari.
```

### Solution — AmaninAI
```
Staff TU / Admin besok:
1. Ketik: "Laporan [apa] [kapan], kirim ke [siapa]"
⏱️ Waktu: 5 detik. Selesai.
```

### Contoh Lintas Sektor

```
🏢 Bisnis:     "Laporan penjualan 3 cabang hari ini, kirim ke owner"
🏥 Puskesmas:  "Pasien BPJS hari ini, obat yang hampir habis"
🏫 Sekolah:    "Absensi kelas 6A minggu ini, siswa yang sering terlambat"
🏛️ Dinas:      "Surat masuk yang belum disposisi, deadline besok"
```

---

## 4. Setup Wizard & Template Organisasi

### 4.1 1-Click Installer (Fase 2 — Public)

```bash
curl -fsSL https://raw.githubusercontent.com/katamsacorp-max/amaninAi/main/install.sh | bash
```

- Auto-detect OS & install dependencies
- Auto-download model AI kecil (1-3 GB)
- 5-10 menit langsung siap pakai

### 4.2 Setup Wizard (5 Step)

```
Step 1: Selamat Datang + Nama Organisasi
Step 2: Pilih Sektor → auto-config tools
Step 3: Hubungkan AI (Ollama lokal / OpenAI cloud)
Step 4: Hubungkan Data (ERP, database, CSV)
Step 5: Undang Tim → Selesai!
```

### 4.3 Template per Sektor

| Sektor | Tools Bawaan | Konektor Data |
|---|---|---|
| 🏢 Bisnis | Laporan penjualan, stok, PO, piutang | ERP, POS, Excel |
| 🏥 Kesehatan | Rekam medis, antrian, stok obat, rujukan | SIK, P-Care, Excel |
| 🏫 Pendidikan | Jadwal, absensi, nilai, raport, surat | Dapodik, Excel |
| 🏛️ Pemerintah | Surat, disposisi, arsip, laporan | SIKD, SIPD, Excel |
| 🎛️ Custom | Pilih dari 20+ tools | REST API, SQL, CSV |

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

## 11. Spesifikasi Teknis — Backend

### 11.1 Database Schema

```sql
-- ============================================
-- AmaninAI Database Schema (SQLite)
-- ============================================

-- Organisasi (1 instance = 1 organisasi)
CREATE TABLE organization (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    name        TEXT NOT NULL,              -- "Katamsacorp", "Puskesmas X"
    sector      TEXT DEFAULT 'custom',      -- business, healthcare, education, government, custom
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- User
CREATE TABLE user (
    id              TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    organization_id TEXT NOT NULL REFERENCES organization(id),
    name            TEXT NOT NULL,
    email           TEXT NOT NULL UNIQUE,
    password_hash   TEXT NOT NULL,          -- bcrypt
    role            TEXT DEFAULT 'member',  -- admin, member
    is_active       BOOLEAN DEFAULT 0,      -- admin must approve
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Session (JWT blacklist + refresh)
CREATE TABLE session (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    user_id     TEXT NOT NULL REFERENCES user(id),
    token_jti   TEXT NOT NULL UNIQUE,       -- JWT ID
    expires_at  TIMESTAMP NOT NULL,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Chat
CREATE TABLE chat (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    user_id     TEXT NOT NULL REFERENCES user(id),
    title       TEXT,                       -- auto-generated dari pesan pertama
    model       TEXT DEFAULT 'llama3.2:3b',
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Message
CREATE TABLE message (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    chat_id     TEXT NOT NULL REFERENCES chat(id),
    role        TEXT NOT NULL,              -- user, assistant, system, tool
    content     TEXT NOT NULL,              -- isi pesan (bisa Markdown)
    tool_calls  TEXT,                       -- JSON: tool calls dari AI
    tool_result TEXT,                       -- JSON: hasil eksekusi tool
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- AI Provider config
CREATE TABLE ai_provider (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    org_id      TEXT NOT NULL REFERENCES organization(id),
    provider    TEXT NOT NULL,              -- ollama, openai, openai_compatible
    base_url    TEXT NOT NULL,              -- http://localhost:11434
    api_key     TEXT,                       -- encrypted (opsional)
    is_default  BOOLEAN DEFAULT 0,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Data Connector (ERP, DB, CSV)
CREATE TABLE data_connector (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    org_id      TEXT NOT NULL REFERENCES organization(id),
    type        TEXT NOT NULL,              -- katamsacore, mysql, postgresql, csv, rest_api
    name        TEXT NOT NULL,              -- "KatamsaCore Victor"
    config      TEXT NOT NULL,              -- JSON: {url, api_key, database, table, ...}
    is_active   BOOLEAN DEFAULT 1,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tool (enabled/disabled per organisasi)
CREATE TABLE tool (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    org_id      TEXT NOT NULL REFERENCES organization(id),
    tool_name   TEXT NOT NULL,              -- report_generator, stock_checker, po_creator
    is_enabled  BOOLEAN DEFAULT 1,
    config      TEXT,                       -- JSON: custom config per tool
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Setup wizard progress
CREATE TABLE setup_progress (
    org_id      TEXT PRIMARY KEY REFERENCES organization(id),
    step        INTEGER DEFAULT 0,          -- 0=belum, 1=akun, 2=AI, 3=data, 4=invite, 5=done
    completed   BOOLEAN DEFAULT 0,
    updated_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Error report (lokal, anonim)
CREATE TABLE error_log (
    id          TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
    error_type  TEXT NOT NULL,
    traceback   TEXT NOT NULL,              -- sanitized
    feature     TEXT,                       -- chat, tool_x, setup
    version     TEXT,
    os_type     TEXT,
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Indexes
CREATE INDEX idx_chat_user ON chat(user_id);
CREATE INDEX idx_message_chat ON message(chat_id);
CREATE INDEX idx_message_created ON message(created_at);
CREATE INDEX idx_session_user ON session(user_id);
```

### 11.2 API Endpoints

```
BASE URL: http://localhost:8000/api/v1

AUTH ─────────────────────────────────────────────
  POST   /auth/register          ← Register user
  POST   /auth/login             ← Login → JWT token
  POST   /auth/refresh           ← Refresh token
  GET    /auth/me                ← Current user info

SETUP WIZARD ──────────────────────────────────────
  GET    /setup/status           ← Cek progress setup
  POST   /setup/organization     ← Step 1: buat organisasi
  POST   /setup/admin            ← Step 2: buat admin account
  POST   /setup/ai-provider      ← Step 3: konek AI model
  POST   /setup/data-connector   ← Step 4: konek data source
  POST   /setup/invite           ← Step 5: invite team
  POST   /setup/complete         ← Tandai setup selesai
  GET    /setup/templates        ← List template organisasi

CHAT ──────────────────────────────────────────────
  GET    /chats                  ← List chat user
  POST   /chats                  ← Buat chat baru
  GET    /chats/:id              ← Detail chat + messages
  DELETE /chats/:id              ← Hapus chat
  POST   /chats/:id/messages     ← Kirim pesan → SSE streaming
  GET    /chats/:id/stream       ← SSE stream (reconnect)

TOOLS ──────────────────────────────────────────────
  GET    /tools                  ← List tools tersedia
  POST   /tools/:name/execute    ← Eksekusi tool manual
  POST   /tools/:name/preview   ← Preview hasil (draft)
  POST   /tools/:name/accept    ← ACCEPT draft → eksekusi final

CONNECTORS ─────────────────────────────────────────
  GET    /connectors             ← List konektor terpasang
  POST   /connectors             ← Tambah konektor baru
  DELETE /connectors/:id         ← Hapus konektor
  POST   /connectors/:id/test    ← Test koneksi

ADMIN ──────────────────────────────────────────────
  GET    /admin/users            ← List user
  POST   /admin/users/:id/approve ← Approve user
  POST   /admin/users/:id/reset-password ← Reset password
  GET    /admin/tools            ← Manage tools
  PUT    /admin/tools/:id        ← Enable/disable tool

SYSTEM ──────────────────────────────────────────────
  GET    /health                 ← Health check
  GET    /version                ← Version info
  POST   /version/check          ← Check update (ON-DEMAND)
  POST   /errors/report          ← Kirim error report (anonim)
```

### 11.3 Tool Execution Pipeline

```
User: "Laporan penjualan Victor hari ini"
      │
      ▼
┌──────────────────────────────────────────────────────┐
│ 1. CHAT ROUTER — POST /api/v1/chats/:id/messages     │
│    Terima pesan user, simpan ke DB                    │
└──────────────────────┬───────────────────────────────┘
                       ▼
┌──────────────────────────────────────────────────────┐
│ 2. CONTEXT BUILDER                                    │
│    - Ambil history chat (10 pesan terakhir)           │
│    - Inject system prompt + tools definition          │
│    - Format ke format LLM provider                    │
│                                                       │
│    System Prompt:                                     │
│    "Kamu adalah AmaninAI, asisten AI lokal.           │
│     Bantu user dengan tugas-tugas berikut:            │
│     Kamu punya akses ke tools:                        │
│     - generate_report: buat laporan penjualan         │
│     - check_stock: cek stok barang                    │
│     - create_po: buat purchase order                  │
│     ...                                               │
│     Kalau user minta sesuatu yang butuh data,         │
│     PASTIKAN pakai tools — jangan mengarang."         │
└──────────────────────┬───────────────────────────────┘
                       ▼
┌──────────────────────────────────────────────────────┐
│ 3. LLM CALL (Ollama / OpenAI)                        │
│    Stream token ke user + deteksi tool_call           │
│                                                       │
│    Response LLM:                                     │
│    "Baik, saya akan mengecek laporan..."             │
│    + tool_call: {                                    │
│        "name": "generate_report",                    │
│        "args": {                                     │
│          "entity": "Victor Computer",                │
│          "period": "today"                           │
│        }                                             │
│      }                                               │
└──────────────────────┬───────────────────────────────┘
                       ▼
┌──────────────────────────────────────────────────────┐
│ 4. TOOL EXECUTOR                                     │
│    - Validasi args                                    │
│    - Cek permission user                              │
│    - Panggil function: generate_report(...)           │
│    - Function query ERP connector → data              │
│    - Return hasil (DRAFT — belum final)              │
└──────────────────────┬───────────────────────────────┘
                       ▼
┌──────────────────────────────────────────────────────┐
│ 5. RESPONSE BUILDER                                  │
│    - Format hasil tool jadi Markdown/card            │
│    - Kirim SSE event: tool_result                    │
│    - Tampilkan tombol [✅ ACCEPT] [✏️ REVISI]        │
│                                                       │
│    SSE events:                                        │
│    event: message   data: {"token": "Baik"}           │
│    event: message   data: {"token": ", saya"}         │
│    ...                                                │
│    event: tool_call data: {"name":"generate_report"}  │
│    event: tool_result data: {"status":"draft", ...}   │
└──────────────────────┬───────────────────────────────┘
                       ▼
┌──────────────────────────────────────────────────────┐
│ 6. USER ACTION (via SSE callback)                    │
│                                                       │
│    Kalau ACCEPT:                                     │
│    → POST /api/v1/tools/:name/accept                 │
│    → Tool eksekusi final (kirim PO, simpan ke ERP)   │
│    → Simpan hasil ke message DB                      │
│                                                       │
│    Kalau REVISI:                                     │
│    → User ketik revisi ("pakai format PDF")          │
│    → LLM dipanggil lagi dengan feedback              │
│    → Tool re-run dengan argumen baru                 │
└──────────────────────────────────────────────────────┘
```

### 11.4 SSE Streaming Format

```
Client connect: GET /api/v1/chats/:id/stream
Authorization: Bearer <jwt>

=== Event types ===

# 1. Token streaming (kata per kata)
event: token
data: {"content": "Baik"}

event: token
data: {"content": ", saya"}

# 2. Tool call detected
event: tool_call
data: {"name": "generate_report", "args": {"entity": "Victor", "period": "today"}}

# 3. Tool result (DRAFT)
event: tool_result
data: {
  "status": "draft",
  "tool": "generate_report",
  "result": {
    "type": "report_card",
    "title": "Laporan Penjualan Victor Computer",
    "date": "10 Juli 2026",
    "data": {"total": 12500000, "transactions": 15},
    "actions": ["accept", "revise"]
  }
}

# 4. Done
event: done
data: {"message_id": "abc123"}

# 5. Error
event: error
data: {"code": "TOOL_FAILED", "message": "Gagal konek ke ERP"}
```

---

## 12. Spesifikasi Teknis — Frontend

### 12.1 Tech: HTMX + Alpine.js + Tailwind CSS

```
┌──────────────────────────────────────────────────────┐
│  LIBRARY        │  SIZE    │  FUNGSI                  │
├─────────────────┼──────────┼──────────────────────────┤
│  HTMX           │  14 KB   │  Dynamic HTML swap, SSE  │
│  Alpine.js      │  15 KB   │  Reactive state, modal   │
│  Tailwind CSS   │  CDN     │  Utility-first styling   │
│  TOTAL          │  ~30 KB  │  (lebih ringan dari       │
│                 │          │   jQuery aja!)            │
└──────────────────────────────────────────────────────┘
```

### 12.2 Color Scheme — "Aman & Profesional"

```
┌──────────────────────────────────────────────────────┐
│                                                      │
│  PRIMER:     🔵 #1E40AF  (Biru Tua — Aman)           │
│  SEKUNDER:   🟢 #059669  (Hijau — Sukses/ACCEPT)     │
│  AKSEN:      🟠 #EA580C  (Oranye — Action/Highlight) │
│  DANGER:     🔴 #DC2626  (Merah — Tolak/Hapus)        │
│                                                      │
│  BACKGROUND: ⬜ #F8FAFC  (Putih kebiruan)             │
│  SIDEBAR:    ⬛ #1E293B  (Dark navy)                  │
│  TEXT:       ⬛ #0F172A  (Hampir hitam)               │
│  TEXT MUTED: ⬜ #64748B  (Abu-abu)                    │
│                                                      │
│  CHAT USER:  🔵 #DBEAFE  (Biru muda)                 │
│  CHAT AI:    ⬜ #F1F5F9  (Abu-abu terang)             │
│                                                      │
└──────────────────────────────────────────────────────┘
```

### 12.3 Wireframe — Main Chat

```
┌──────────────────────────────────────────────────────────────┐
│  🛡️ AmaninAI          📊 Laporan  📦 Stok  💰 Piutang  👤 M.Noor │ topbar
├────────────────┬─────────────────────────────────────────────┤
│                │                                             │
│  💬 Chat Baru  │  👤 Kamu                            10:30  │
│                │  ┌─────────────────────────────────────┐   │
│  ───────────── │  │ Laporan penjualan Victor hari ini   │   │
│  📋 History    │  └─────────────────────────────────────┘   │
│  • Laporan..   │                                             │
│  • Stok pulpen │  🤖 AmaninAI                        10:31  │
│  • Meeting..   │  ┌─────────────────────────────────────┐   │
│                │  │ 📊 Laporan Penjualan Victor          │   │
│  ───────────── │  │                                     │   │
│  ⚙️ Settings   │  │ Total: Rp 12.500.000                │   │
│  🚪 Logout     │  │ Transaksi: 15                       │   │
│                │  │                                     │   │
│                │  │ [✅ ACCEPT] [✏️ REVISI] [📥 PDF]    │   │
│                │  └─────────────────────────────────────┘   │
│                │                                             │
│                │  ┌─────────────────────────────────────┐   │
│                │  │ Ketik perintah di sini...      📎 ▶️│   │
│                │  └─────────────────────────────────────┘   │
│                │                                             │
├────────────────┴─────────────────────────────────────────────┤
│  AmaninAI v1.0 · 100% lokal · AGPL-3.0                       │ footer
└──────────────────────────────────────────────────────────────┘
```

### 12.4 Wireframe — Setup Wizard

```
┌──────────────────────────────────────────────────────────────┐
│                                                              │
│                    🛡️ AmaninAI                               │
│              "Lokal AI Asisten Kamu"                         │
│                                                              │
│  ● Step 1    ○ Step 2    ○ Step 3    ○ Step 4    ○ Step 5  │ progress
│  ─────────────────────────────────────────────────────────  │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │                                                      │   │
│  │  🎉 Selamat Datang!                                  │   │
│  │                                                      │   │
│  │  AmaninAI adalah AI assistant yang jalan di server   │   │
│  │  kamu sendiri. Gak perlu internet. Data 100% aman.   │   │
│  │                                                      │   │
│  │  Setup ini akan memandu kamu dalam 3-5 menit.        │   │
│  │                                                      │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  Nama Organisasi                                     │   │
│  │  ┌──────────────────────────────────────────────┐    │   │
│  │  │ PT Maju Jaya                                 │    │   │
│  │  └──────────────────────────────────────────────┘    │   │
│  │                                                      │   │
│  │  Jenis Organisasi                                    │   │
│  │  ┌──────────────────────────────────────────────┐    │   │
│  │  │ 🏢 Bisnis / UKM                         ▼    │    │   │
│  │  └──────────────────────────────────────────────┘    │   │
│  │                                                      │   │
│  │  ┌────────────┐                                      │   │
│  │  │  🚀 Lanjut  │                                      │   │
│  │  └────────────┘                                      │   │
│  └──────────────────────────────────────────────────────┘   │
│                                                              │
└──────────────────────────────────────────────────────────────┘
```

### 12.5 Mobile Layout (Responsive)

```
┌─────────────────────┐
│ 🛡️ AmaninAI    👤  │ topbar (full width)
├─────────────────────┤
│                     │
│ 💬 📊 📦 💰  ⚙️    │ tab bar (tools)
├─────────────────────┤
│                     │
│ 👤 Kamu             │
│ ┌─────────────────┐ │
│ │ Laporan Victor  │ │ chat bubble
│ └─────────────────┘ │
│                     │
│ 🤖 AmaninAI         │
│ ┌─────────────────┐ │
│ │ 📊 Laporan      │ │ tool result
│ │ Total: Rp 12.5M │ │
│ │                 │ │
│ │ [✅] [✏️] [📥] │ │
│ └─────────────────┘ │
│                     │
├─────────────────────┤
│ Ketik perintah... ▶️│ input (sticky bottom)
└─────────────────────┘
```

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
