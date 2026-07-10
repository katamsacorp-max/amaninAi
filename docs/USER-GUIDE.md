# 📘 AmaninAI — Panduan Pemakaian

> Buat tim kantor yang baru pertama kali pakai.  
> Bacaan: 5 menit. Langsung bisa.

---

## Hari Pertama

### 1. Buka AmaninAI

```
Buka browser (Chrome / Firefox / HP juga bisa)
Ketik alamat: http://[ip-server]:8000

Contoh: http://192.168.20.101:8000
```

### 2. Daftar Akun (1x aja)

```
1. Klik "Daftar"
2. Isi:
   - Nama lengkap
   - Email
   - Password (minimal 6 karakter)
3. Klik "Daftar"
4. Admin akan approve akun kamu
5. Setelah approved → login dengan email & password
```

---

## Cara Pakai — Gampang Banget

### Aturan Utama
> **"Ketik apa yang kamu mau, kayak ngomong ke asisten beneran."**

Gak perlu format khusus. Gak perlu klik-klik menu.  
Langsung aja ketik perintah.

---

## 📊 Contoh 1: Laporan Penjualan

### Kamu ketik:
```
Laporan penjualan Victor Computer hari ini
```

### AI bakal kasih:
```
📊 Laporan Penjualan Victor Computer
Tanggal: 10 Juli 2026

Total Transaksi : 15
Total Penjualan : Rp 12.500.000

Top Produk:
1. Laptop ASUS   - Rp 4.500.000
2. Monitor LG     - Rp 3.200.000
3. SSD 1TB        - Rp 2.800.000

[Kirim ke Email] [Download PDF]
```

### Variasi perintah:
| Perintah | Hasil |
|---|---|
| "Laporan Victor minggu ini" | Laporan 7 hari terakhir |
| "Bandingin penjualan Victor vs Delta hari ini" | Side-by-side comparison |
| "Laporan semua cabang bulan ini" | 3 cabang sekaligus |
| "Top 5 produk Pena Lucu minggu ini" | Ranking produk |

---

## 📦 Contoh 2: Cek Stok + Bikin PO

### Kamu ketik:
```
Stok pulpen di Pena Lucu habis gak? Kalau kurang bikinin PO
```

### AI bakal kasih:
```
📦 Stok Pulpen — Pena Lucu

Pulpen Biru    : 23 pcs ⚠️ (minimal 100)
Pulpen Hitam   : 156 pcs ✅
Pulpen Merah   : 89 pcs ⚠️ (minimal 100)

📝 Yang perlu di-PO:
- Pulpen Biru : 200 pcs
- Pulpen Merah : 100 pcs
Estimasi total: Rp 750.000

[✅ ACCEPT] [✏️ Revisi]
```

### Kalau kamu klik ACCEPT:
PO langsung masuk ke sistem. Supplier dapat email otomatis.

### Kalau kamu klik REVISI:
Ketik apa yang mau diubah, misal:
```
Pulpen biru jadi 300 aja. Suppliernya PT XYZ.
```
AI bakal update draft-nya.

---

## 💰 Contoh 3: Cek Piutang

### Kamu ketik:
```
Piutang yang jatuh tempo minggu ini
```

### AI bakal kasih:
```
💰 Piutang Jatuh Tempo — 7-14 Juli 2026

PT Maju Jaya       Rp 5.000.000  (10 Juli)
CV Sumber Rejeki   Rp 2.500.000  (12 Juli)
Toko ABC           Rp 1.200.000  (14 Juli)

TOTAL: Rp 8.700.000

Mau kirim email tagihan?
[📧 Kirim Semua] [📧 Pilih satu-satu] [❌ Nanti aja]
```

---

## 📧 Contoh 4: Kirim Email

### Kamu ketik:
```
Kirim tagihan ke PT Maju Jaya, nominal 5 juta, jatuh tempo 10 Juli
```

### AI bakal kasih:
```
📧 Draft Email:

Kepada: finance@majujaya.co.id
Subjek: Tagihan Jatuh Tempo — 10 Juli 2026

Yth. Bagian Keuangan PT Maju Jaya,

Bersama ini kami sampaikan tagihan sebesar
Rp 5.000.000 yang jatuh tempo pada 10 Juli 2026.

[Lampiran: Invoice #INV-2026-0710]

[✅ Kirim] [✏️ Edit dulu]
```

---

## 📅 Contoh 5: Jadwal & Pengingat

### Kamu ketik:
```
Ingetin meeting supplier besok jam 10 pagi
```
```
Jadwalkan evaluasi bulanan hari Jumat jam 2 siang, semua manager wajib hadir
```

### AI bakal kasih:
```
✅ Tercatat!

📅 Meeting Supplier
   Kamis, 11 Juli 2026 — 10:00 WIB
   
   Besok jam 9:30 kamu dapat notifikasi pengingat.
   [Tambah ke Google Calendar] [Undang peserta]
```

---

## 🎯 Tips Biar Makin Cepet

| Tips | Contoh |
|---|---|
| 🗣️ **To the point** | Bukan: "Tolong ya kalau bisa dicek..." Tapi: "Cek stok pulpen Pena Lucu" |
| 🔢 **Sebutkan angka** | "3 hari terakhir", "Top 5", "Bulan Juni" |
| 🏷️ **Sebutkan entitas** | "Victor", "Pena Lucu", bukan "toko yang satunya" |
| ✏️ **Minta revisi bebas** | "Tambahin grafik", "Kirim ke Bu Gina", "Pakai Bahasa Indonesia formal" |
| 📱 **HP bisa** | Buka dari HP — tampilannya menyesuaikan |

---

## ❓ Tanya Jawab

### Q: Aman gak data saya?
**A:** 100% aman. Semua data ada di server kantor sendiri. Gak ada yang dikirim ke cloud atau pihak ketiga. Itu kenapa namanya "Amanin" AI.

### Q: Kalau AI salah?
**A:** Semua tindakan pakai sistem **draft dulu**. AI kasih preview, kamu ACCEPT atau REVISI. Gak akan ada yang otomatis jalan tanpa persetujuan kamu.

### Q: Bisa akses dari rumah?
**A:** Kalau kantor sudah setup remote access (Tailscale/VPN), bisa. Tanya admin IT.

### Q: Model AI apa yang dipakai?
**A:** Bisa macem-macem. Default pakai model lokal (Ollama) yang jalan di server kantor. Bisa juga konek ke OpenAI kalau dibutuhkan.

### Q: Kalau error atau stuck?
**A:** Laporkan ke admin IT. AmaninAI punya fitur error report otomatis (anonim, aman) yang bantu kami perbaiki bug.

---

## 🆘 Butuh Bantuan?

1. **Error / Bug** → Lapor ke admin IT
2. **Fitur baru** → Sampaikan ke Mas Noor
3. **Gak ngerti** → Tanya teman yang udah biasa pakai
4. **Dokumentasi lengkap** → Lihat `PRD-v1.md`

---

> **Ingat: AmaninAI itu asisten kamu. Perlakukan kayak asisten beneran — makin jelas perintahnya, makin bagus hasilnya.** 🚀
