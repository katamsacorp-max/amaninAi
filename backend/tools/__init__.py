"""Tool registry — dispatch tool calls from LLM."""
import json


async def execute_tool(tool_name: str, tool_args: dict) -> str:
    """Execute a tool by name and return result as JSON string."""
    if tool_name == "generate_laporan_penjualan":
        from backend.tools.report_generator import generate_laporan
        return json.dumps(await generate_laporan(**tool_args), ensure_ascii=False)

    elif tool_name == "cek_stok":
        from backend.tools.stock_checker import cek_stok
        return json.dumps(await cek_stok(**tool_args), ensure_ascii=False)

    elif tool_name == "buat_po":
        from backend.tools.po_creator import buat_po
        return json.dumps(await buat_po(**tool_args), ensure_ascii=False)

    else:
        return json.dumps({"error": f"Tool '{tool_name}' tidak dikenal"}, ensure_ascii=False)
