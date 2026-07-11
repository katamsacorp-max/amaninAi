"""Laporan Penjualan — demo generator (mock data, nanti connect ERP)."""
import random
from datetime import datetime


async def generate_laporan(entity: str = "semua", periode: str = "hari ini") -> dict:
    """Generate laporan penjualan mock. Nanti akan query ke ERP."""
    # Mock data — nanti diganti query ke KatamsaCore API
    total_transaksi = random.randint(8, 25)
    total_penjualan = random.randint(3_000_000, 25_000_000)

    produk_sample = [
        {"nama": "Laptop ASUS", "jumlah": random.randint(1, 5), "total": random.randint(4_000_000, 8_000_000)},
        {"nama": "Monitor LG 24\"", "jumlah": random.randint(2, 8), "total": random.randint(2_000_000, 6_000_000)},
        {"nama": "SSD 1TB", "jumlah": random.randint(3, 10), "total": random.randint(1_500_000, 4_000_000)},
        {"nama": "Keyboard Mechanical", "jumlah": random.randint(2, 12), "total": random.randint(500_000, 2_000_000)},
        {"nama": "Mouse Wireless", "jumlah": random.randint(5, 20), "total": random.randint(300_000, 1_500_000)},
    ]
    top_produk = random.sample(produk_sample, min(3, len(produk_sample)))

    return {
        "status": "draft",
        "tool": "generate_laporan",
        "result": {
            "type": "laporan_penjualan",
            "title": f"Laporan Penjualan — {entity}",
            "periode": periode,
            "dibuat": datetime.now().strftime("%d %B %Y, %H:%M"),
            "data": {
                "total_transaksi": total_transaksi,
                "total_penjualan": total_penjualan,
                "rata_rata": total_penjualan // total_transaksi,
                "top_produk": top_produk,
            },
            "catatan": "⚠️ Data demo — belum terkoneksi ke ERP. Nanti akan real-time dari KatamsaCore.",
        },
    }
