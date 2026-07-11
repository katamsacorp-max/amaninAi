# 🛡️ AmaninAI — PRD v3 Changelog

> Update: 11 Juli 2026 — LLM Integration + Tools MVP

---

## 🔥 v3 Changes (from v2)

### LLM Integration — Chat Nyala!

| Item | Detail |
|---|---|
| **LLM Provider** | Atlas Cloud (`https://api.atlascloud.ai/v1`) — OpenAI-compatible API |
| **Default Model** | `openai/gpt-5.5` — 1M context, fast, powerful |
| **Env Vars** | `ATLASCLOUD_API_KEY` + `ATLASCLOUD_BASE_URL` |
| **File** | `backend/utils/llm.py` — chat completion, streaming, system prompt builder, tool definitions |

### 3 Tools MVP — Working!

| Tool | Function | File |
|---|---|---|
| **generate_laporan_penjualan** | Generate laporan penjualan (entity + periode) | `backend/tools/report_generator.py` |
| **cek_stok** | Cek stok barang (produk + lokasi) | `backend/tools/stock_checker.py` |
| **buat_po** | Buat draft Purchase Order (supplier + items) | `backend/tools/po_creator.py` |

### Tool Calling Pipeline

```
User: "Laporan penjualan Victor hari ini"
    │
    ▼
GPT-5.5: detect intent → tool_call: generate_laporan_penjualan(args)
    │
    ▼
Tool Executor: run report_generator → mock data (nanti real ERP)
    │
    ▼
GPT-5.5: format hasil → Markdown table + summary
    │
    ▼
UI: Chat bubble + Tool card [ACCEPT] [REVISI] [DOWNLOAD]
```

### Architecture Summary

```
Browser (HTMX + Alpine.js)
    │
    ▼
FastAPI (main.py)
    ├── POST /chat/:id → _chat_with_llm()
    │   ├── Build messages (system prompt + history)
    │   ├── Call Atlas Cloud GPT-5.5
    │   ├── If tool_call → execute tool → call LLM again
    │   └── Return HTML partial / redirect
    │
    ├── GET /workspace/tab/* → HTMX tab fragments
    ├── WS /ws/terminal → xterm.js terminal
    └── API /api/v1/files → file browser
```

### Files Changed (v2 → v3)

| File | Status |
|---|---|
| `backend/utils/llm.py` | 🆕 Atlas Cloud client |
| `backend/tools/__init__.py` | 🆕 Tool registry |
| `backend/tools/report_generator.py` | 🆕 Laporan penjualan |
| `backend/tools/stock_checker.py` | 🆕 Cek stok |
| `backend/tools/po_creator.py` | 🆕 Purchase Order |
| `backend/routers/chat.py` | 🔄 LLM + tools integration |
| `backend/main.py` | 🔄 `_chat_with_llm()` + GPT-5.5 default |
| `backend/env.py` | (unchanged — ATLAS keys from env) |

---

## ✅ Verified Test Flow

```
Register → Login → Chat "Laporan penjualan Victor hari ini"
→ GPT-5.5 calls generate_laporan_penjualan tool
→ Tool returns mock data
→ GPT-5.5 formats with Markdown table
→ Chat bubble + Tool card rendered ✅
```

---

## 🚧 Next: ERP Connector + Production Deploy

- Konek ke KatamsaCore API (.101:8107) untuk data real
- Ganti mock data dengan query ERP
- Docker deploy ke .101 + NPM proxy
- Human-in-the-loop: ACCEPT → kirim PO ke ERP
