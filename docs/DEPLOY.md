# 🚀 AmaninAI — Panduan Deploy

> Buat admin IT / yang setup server.

---

## Kebutuhan Sistem

| Komponen | Minimum | Rekomendasi |
|---|---|---|
| **OS** | Linux (Ubuntu/Debian) | Ubuntu 22.04+ |
| **RAM** | 8 GB | 16 GB |
| **Storage** | 20 GB | 50 GB (SSD) |
| **CPU** | 4 core | 8 core |
| **GPU** | ❌ Gak wajib | NVIDIA (opsional, buat Ollama lebih cepat) |
| **Docker** | ✅ Wajib | v24+ |
| **Docker Compose** | ✅ Wajib | v2+ |

> 💡 **CasaOS user?** AmaninAI kompatibel dengan CasaOS — tinggal tambah custom Docker compose.

---

## Langkah Deploy

### 1. Clone / Download

```bash
cd /opt/data/Projects
git clone [repo-url] amaninai
cd amaninai
```

### 2. Konfigurasi Environment

```bash
cp .env.example .env
nano .env
```

**Isi minimal:**
```env
# Wajib diisi
SECRET_KEY=ubah-ke-random-string-minimal-32-karakter
ERP_BASE_URL=http://192.168.20.101:8107

# Ollama (kalau pakai lokal)
OLLAMA_BASE_URL=http://192.168.20.101:11434

# OpenAI (kalau mau fallback cloud)
OPENAI_API_KEY=sk-***  # opsional
OPENAI_BASE_URL=https://api.openai.com/v1  # opsional

# Email (buat tool kirim email)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASS=your-app-password
```

### 3. Jalankan

```bash
# Build & start
docker compose up -d --build

# Cek status
docker compose ps
docker compose logs amaninai
```

### 4. Akses

```
Buka: http://[IP-SERVER]:8000

Contoh lokal: http://localhost:8000
Contoh LAN:   http://192.168.20.101:8000
```

### 5. Setup Admin

```
1. User pertama yang daftar → otomatis jadi admin
2. Approve user lain dari panel admin
3. Semua user otomatis masuk grup "Tim Inti"
```

---

## Update

```bash
# Stop
docker compose down

# Pull update
git pull

# Rebuild
docker compose up -d --build
```

Data di `/app/data/amaninai.db` **tidak akan hilang** selama folder `data/` tidak dihapus.

---

## Troubleshooting

| Masalah | Solusi |
|---|---|
| **Gak bisa konek ke ERP** | Cek `ERP_BASE_URL` di `.env`, pastikan 1 network |
| **Ollama gak merespon** | Cek `OLLAMA_BASE_URL`, pastikan Ollama jalan |
| **Port 8000 bentrok** | Ubah `ports` di `docker-compose.yml` |
| **Database corrupt** | Restore dari `/app/data/backup/` |
| **Lupa password** | Admin bisa reset dari panel |

---

## Backup

```bash
# Backup database
cp /opt/data/amaninai/backend/data/amaninai.db ~/backup/amaninai-$(date +%Y%m%d).db

# Atau via cron (backup harian jam 2 pagi)
0 2 * * * cp /opt/data/amaninai/backend/data/amaninai.db ~/backup/amaninai-$(date +\%Y\%m\%d).db
```

---

## Uninstall

```bash
docker compose down -v
rm -rf /opt/data/Projects/amaninai
```
