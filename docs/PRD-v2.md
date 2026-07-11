# 🛡️ AmaninAI — Product Requirements Document v2

> **"Lokal AI Asisten Kamu"**
> AI assistant lokal untuk semua organisasi Indonesia. Dari Puskesmas sampai Kantor Desa, dari Sekolah sampai UKM. Satu perintah, selesai dalam detik.

---

## 📋 Changelog dari v1

| Perubahan | Detail |
|---|---|
| **🆕 UI Workspace** | Redesign total: sidebar sessions + multi-tab main area (Chat, File, Terminal, Tools) |
| **🆕 Session Manager** | Sidebar kiri jadi session-based (mirip Hermes Agent/Odysseus), bukan cuma chat history |
| **🆕 4-Tab Workspace** | Chat, File Browser, Terminal (admin), Tools Visual |
| **🔄 Setup Wizard** | Integrasi sebagai "session khusus" di sidebar — bukan halaman terpisah |
| **🔄 Tech Stack** | Zero-JS → HTMX + Alpine.js + xterm.js (untuk terminal) |

---

## 12. Spesifikasi Teknis — Frontend v2

### 12.1 Filosofi UI: "1 Session = 1 Proses Kerja"

Bukan cuma chatbot. AmaninAI adalah **workspace AI** di mana setiap session adalah konteks kerja utuh: punya chat sendiri, file sendiri, tools yang relevan.

**Inspirasi**: Hermes Agent Web UI + Odysseus (sidebar sessions + multi-tab workspace).

### 12.2 Tech Stack

| Library | Size | Fungsi |
|---|---|---|
| **HTMX** | 14 KB | Dynamic HTML swap, SSE streaming, tab switching |
| **Alpine.js** | 15 KB | Reactive sidebar, session search, context menu |
| **xterm.js** | ~100 KB | Terminal embedded (admin only) |
| **Custom CSS** | ~10 KB | Local, offline-first, utility-class system |
| **TOTAL** | ~140 KB | Ringan, gak perlu framework besar |

### 12.3 Color Scheme (Tetap dari v1)

```
PRIMER:     🔵 #1E40AF  (Biru Tua — Aman)
SEKUNDER:   🟢 #059669  (Hijau — Sukses/ACCEPT)
AKSEN:      🟠 #EA580C  (Oranye — Action/Highlight)
DANGER:     🔴 #DC2626  (Merah — Tolak/Hapus)
BACKGROUND: ⬜ #F8FAFC  (Putih kebiruan)
SIDEBAR:    ⬛ #1E293B  (Dark navy)
CHAT USER:  🔵 #DBEAFE  (Biru muda)
CHAT AI:    ⬜ #F1F5F9  (Abu-abu terang)
```

### 12.4 Layout Makro

```
┌──────────────────────────────────────────────────────────────────────┐
│ 🛡️ AmaninAI          [Session: 📊 Laporan Bulanan]     👤 Mas Noor  │ topbar
├─────────────┬────────────────────────────────────────────────────────┤
│             │                                                        │
│  SESSIONS   │  [💬 Chat] [📁 File] [🖥️ Terminal] [📊 Tools]       │ tab bar
│             │                                                        │
│  🔍 Cari..  │  ┌────────────────────────────────────────────────┐   │
│             │  │  (konten tab aktif — lihat wireframe per tab)  │   │
│  ➕ Baru    │  │                                                │   │
│             │  └────────────────────────────────────────────────┘   │
│  📊 Laporan │                                                        │
│    Bulanan● │                                                        │
│             │                                                        │
│  📦 Stok    │                                                        │
│    Gudang   │                                                        │
│             │                                                        │
│  💰 Tagihan │                                                        │
│    Customer │                                                        │
│             │                                                        │
│  ────────── │                                                        │
│             │                                                        │
│  ⚙️ Setup   │                                                        │
│  🏢 Org     │                                                        │
│  👥 Tim     │                                                        │
│  🔌 Konektor│                                                        │
│  🚪 Keluar  │                                                        │
│             │                                                        │
└─────────────┴────────────────────────────────────────────────────────┘
```

### 12.5 Wireframe — Tab 💬 Chat

```
┌──────────────────────────────────────────────────────────────────┐
│                                                                  │
│  👤 Kamu                                                   10:30 │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Laporan penjualan Victor minggu ini                       │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  🤖 AmaninAI                                              10:31  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ 📊 Laporan Penjualan — Victor Computer                    │   │
│  │                                                          │   │
│  │ Total Transaksi : 15                                     │   │
│  │ Total Penjualan : Rp 12.500.000                          │   │
│  │                                                          │   │
│  │ [✅ ACCEPT] [✏️ REVISI] [📥 Download PDF]               │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ Ketik perintah di sini...                     🌐  ▶️    │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 12.6 Wireframe — Tab 📁 File Browser

```
┌──────────────────────────────────────────────────────────────────┐
│  /exports/                                          [📂 Folder]  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ 📄 laporan_penjualan_2026-07-11.pdf              2.1 MB  │   │
│  │ 📄 po_draft_victor_2026-07-10.csv                 45 KB   │   │
│  │ 📄 stok_pena_lucu_2026-07-09.xlsx                128 KB   │   │
│  │ 📄 tagihan_jatuh_tempo_2026-07-08.csv              12 KB   │   │
│  │                                                          │   │
│  │ 📁 backup/                                    [📂 Buka]  │   │
│  │ 📁 templates/                                 [📂 Buka]  │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  [📥 Download] [🗑️ Hapus] [📋 Copy Path]                       │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 12.7 Wireframe — Tab 🖥️ Terminal (Admin Only)

```
┌──────────────────────────────────────────────────────────────────┐
│  Terminal — AmaninAI                                            │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ $ curl http://192.168.20.101:8107/api/v1/health           │   │
│  │ {"status":"ok","version":"1.0.0"}                         │   │
│  │                                                            │   │
│  │ $ ollama list                                              │   │
│  │ llama3.2:3b    2.0 GB    ...                              │   │
│  │                                                            │   │
│  │ $ docker ps                                                │   │
│  │ CONTAINER ID  IMAGE         STATUS                        │   │
│  │ abc123        amaninai      Up 2 hours                    │   │
│  │                                                            │   │
│  │ $ █                                                        │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
│  ⚠️ Terminal hanya untuk admin IT. Jangan eksekusi perintah    │
│     yang tidak dikenal.                                         │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 12.8 Wireframe — Tab 📊 Tools Visual

```
┌──────────────────────────────────────────────────────────────────┐
│  Tools — Status & History                                       │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐   │
│  │ 🟢 report_generator          Aktif · 23 eksekusi          │   │
│  │    Last: 2 menit lalu · "Laporan penjualan Victor"        │   │
│  │    [▶️ Test] [📋 History] [⚙️ Config]                    │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │ 🟢 stock_checker             Aktif · 15 eksekusi          │   │
│  │    Last: 5 menit lalu · "Stok pulpen Pena Lucu"           │   │
│  │    [▶️ Test] [📋 History] [⚙️ Config]                    │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │ 🟢 po_creator                Aktif · 8 eksekusi           │   │
│  │    Last: 1 jam lalu · "PO pulpen 500 ke Supplier ABC"     │   │
│  │    [▶️ Test] [📋 History] [⚙️ Config]                    │   │
│  ├──────────────────────────────────────────────────────────┤   │
│  │ ⚪ piutang_checker            Inaktif                     │   │
│  │    [▶️ Enable] [⚙️ Config]                               │   │
│  └──────────────────────────────────────────────────────────┘   │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

### 12.9 Sidebar Detail: Session Manager

```
┌─────────────┐
│ 🔍 Search   │   ← search/filter sessions
│             │
│ ➕ New Chat  │   ← bikin session baru
│             │
│ ─────────── │
│ AKTIF       │
│ ● Laporan.. │   ← session sedang dibuka (indikator hijau)
│             │
│ ─────────── │
│ 10 Jul 2026 │
│ ○ Stok Gu.. │
│ ○ Setup A.. │
│             │
│ 09 Jul 2026 │
│ ○ Tagihan.. │
│ ○ Rapat T.. │
│             │
│ ─────────── │
│             │
│ ⚙️ Setup    │   ← balik ke wizard (first-time atau reconfig)
│ 🏢 Organi.. │   ← manage organisasi
│ 👥 Tim      │   ← manage users
│ 🔌 Konektor │   ← manage data sources
│             │
│ ─────────── │
│ 🚪 Keluar   │
└─────────────┘
```

**Session object:**
- `id`, `title` (auto dari pesan pertama), `model`, `created_at`, `updated_at`
- Context memory: chat history lengkap dalam session
- Bisa di-rename, archive, delete

### 12.10 Topbar Detail

```
┌──────────────────────────────────────────────────────────────────┐
│ 🛡️ AmaninAI    [Session: 📊 Laporan Bulanan ▼]    🔔  👤 MN  │
└──────────────────────────────────────────────────────────────────┘
```

- **Logo + Nama**: Fixed, klik → ke home/chat baru
- **Session Selector**: Dropdown nama session aktif, bisa ganti session
- **🔔 Notifikasi**: Tool selesai, user baru minta approve, error system
- **👤 User Menu**: Profile, Settings, Logout

### 12.11 Alur Setup Wizard (First-Visit)

```
User pertama kali buka AmaninAI
        │
        ▼
Cek: Ada organisasi di DB?
        │
        ├── BELUM → Redirect /setup
        │         │
        │         ▼
        │   ⚙️ Setup Wizard Session (special sidebar item)
        │   ┌────────────────────────────────────────┐
        │   │ Step 1/5: Nama Org + Sektor             │
        │   │ Step 2/5: Akun Admin                    │
        │   │ Step 3/5: Konek AI (Ollama/OpenAI)      │
        │   │ Step 4/5: Konek Data (skip-able)        │
        │   │ Step 5/5: Selesai → Chat pertama        │
        │   └────────────────────────────────────────┘
        │
        └── SUDAH → Redirect /chat (session terakhir atau baru)
```

### 12.12 Responsive Behavior

```
Desktop (>1024px): Sidebar penuh + Main area (sidebar 260px fixed)
Tablet (768-1024px): Sidebar collapsible (hamburger menu)
Mobile (<768px): Tab bar bottom + full-width main area, sidebar hidden
```

### 12.13 Alur User Setup (Teknisi IT)

```
Teknisi IT install Docker → buka browser
        │
        ▼
FIRST VISIT → Setup Wizard (5 step)
        │
        ▼
Admin login otomatis → Chat jalan
        │
        ▼
Admin invite team → user register → admin approve → login
        │
        ▼
User bisa bikin session sendiri, semua lihat tools yg di-enable admin
```

---

## 13. Roadmap (Updated)

### Fase 1 — MVP (Current)
- [x] PRD v1 + struktur project
- [x] Backend: FastAPI + SQLite + JWT auth
- [x] Frontend HTML simpel (login/register/chat)
- [x] Docker deploy
- [ ] **🔥 PRD v2: UI Workspace (SEDANG DIKERJAKAN)**
  - [ ] Layout sidebar + 4-tab workspace
  - [ ] Session manager
  - [ ] Tab Chat (migrasi + SSE streaming)
  - [ ] Tab File Browser
  - [ ] Tab Terminal (admin)
  - [ ] Tab Tools Visual

### Fase 1B — LLM + Tools
- [ ] Ollama client → chat beneran jalan
- [ ] 3 tools MVP: laporan, cek stok, PO
- [ ] ERP connector ke KatamsaCore

### Fase 2 — Polish
- [ ] Human-in-the-loop (draft → ACCEPT/REVISI)
- [ ] 3 tools tambahan: piutang, email, scheduler
- [ ] Error report system
- [ ] Setup wizard UI di dalam workspace

### Fase 3 — Production
- [ ] Backup/restore
- [ ] Monitoring & health check
- [ ] Dokumentasi lengkap
- [ ] 1-click installer

---

> **"Gak ada yang gak bisa — semua bisa dipelajari."** — Pak Bos
