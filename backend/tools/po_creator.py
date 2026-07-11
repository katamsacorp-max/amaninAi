"""Purchase Order Creator — demo generator (mock data)."""
import random
from datetime import datetime


async def buat_po(supplier: str = "", items: str = "", catatan: str = "") -> dict:
    """Buat draft Purchase Order mock."""

    # Parse items string: "Pulpen Biru:200, Pulpen Merah:100"
    parsed_items = []
    total = 0
    for item_str in items.split(","):
        item_str = item_str.strip()
        if ":" in item_str:
            nama, jumlah = item_str.rsplit(":", 1)
            nama = nama.strip()
            jumlah = int(jumlah.strip())
            harga_satuan = random.randint(2_000, 1_500_000)
            subtotal = harga_satuan * jumlah
            parsed_items.append({
                "nama": nama,
                "jumlah": jumlah,
                "harga_satuan": harga_satuan,
                "subtotal": subtotal,
            })
            total += subtotal

    if not parsed_items:
        parsed_items = [{"nama": items, "jumlah": 1, "harga_satuan": 0, "subtotal": 0}]

    return {
        "status": "draft",
        "tool": "buat_po",
        "result": {
            "type": "draft_po",
            "title": f"Draft PO — {supplier}",
            "nomor": f"PO-{datetime.now().strftime('%Y%m%d')}-{random.randint(100, 999)}",
            "tanggal": datetime.now().strftime("%d %B %Y"),
            "supplier": supplier,
            "items": parsed_items,
            "total": total,
            "catatan": catatan or "",
            "actions": ["accept", "revise"],
            "catatan_sistem": "⚠️ Draft demo — belum terintegrasi ke ERP. ACCEPT nanti akan kirim PO ke KatamsaCore.",
        },
    }
