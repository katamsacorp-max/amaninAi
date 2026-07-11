"""Cek Stok — demo checker (mock data, nanti connect inventory)."""
import random


async def cek_stok(produk: str = "semua", lokasi: str = "semua") -> dict:
    """Cek stok barang mock. Nanti akan query ke inventory DB/ERP."""

    def _minimal_stok(nama: str) -> int:
        # Threshold minimal stok per jenis barang
        thresholds = {"laptop": 5, "pulpen": 100, "kertas": 50, "ssd": 10, "monitor": 5}
        for k, v in thresholds.items():
            if k in nama.lower():
                return v
        return 20

    if "pulpen" in produk.lower():
        items = [
            {"nama": "Pulpen Biru", "stok": random.randint(10, 50), "minimal": 100, "status": "⚠️ Kurang"},
            {"nama": "Pulpen Hitam", "stok": random.randint(100, 200), "minimal": 100, "status": "✅ Aman"},
            {"nama": "Pulpen Merah", "stok": random.randint(30, 95), "minimal": 100, "status": "⚠️ Kurang"},
        ]
    elif "laptop" in produk.lower():
        items = [
            {"nama": "Laptop ASUS", "stok": random.randint(2, 8), "minimal": 5, "status": "⚠️ Kurang"},
            {"nama": "Laptop Lenovo", "stok": random.randint(5, 15), "minimal": 5, "status": "✅ Aman"},
            {"nama": "Laptop HP", "stok": random.randint(1, 6), "minimal": 5, "status": "⚠️ Kurang"},
        ]
    else:
        items = [
            {"nama": produk.title() if produk != "semua" else "Pulpen Biru", "stok": random.randint(20, 120), "minimal": _minimal_stok(produk), "status": "✅ Aman"},
            {"nama": "Kertas A4", "stok": random.randint(30, 80), "minimal": 50, "status": "⚠️ Kurang"},
            {"nama": "Buku Tulis", "stok": random.randint(100, 300), "minimal": 50, "status": "✅ Aman"},
        ]

    return {
        "status": "draft",
        "tool": "cek_stok",
        "result": {
            "type": "cek_stok",
            "title": f"Stok — {produk}",
            "lokasi": lokasi,
            "items": items,
            "total_items": len(items),
            "catatan": "⚠️ Data demo — belum terkoneksi ke inventory. Nanti real-time dari database.",
        },
    }
