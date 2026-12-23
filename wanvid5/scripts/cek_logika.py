#!/usr/bin/env python3
"""cek_logika.py — Validator otomatis konsistensi & anti-tembus untuk adegan wanvid5 (Python murni).
Bekerja 100% di sandbox Claude gratisan (claude.ai) tanpa Chromium/Node.js.

Pemakaian:
    python3 cek_logika.py adegan.py
"""
import ast
import sys
from pathlib import Path


def cek_adegan(path_py: str) -> list[str]:
    src = Path(path_py).read_text(encoding="utf-8")
    issues: list[str] = []

    if "AGE OF PALEMBANG" in src or "engine_aop" in src:
        issues.append("[ATURAN] Jangan mengambil aset dari AGE OF PALEMBANG.")

    tree = ast.parse(src, filename=path_py)
    temas: list[str] = []
    n_langkah = 0
    ada_selamat = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "Langkah":
            n_langkah += 1
            for kw in node.keywords:
                if kw.arg == "tema" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                    temas.append(kw.value.value)
                if kw.arg == "selamat" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
                    ada_selamat = True

    uniq_temas = set(temas)
    if n_langkah < 8:
        issues.append(f"[LANGKAH] Jumlah Langkah={n_langkah} (disarankan >= 10 agar isi >= 40 dtk).")
    if len(uniq_temas) < 3:
        issues.append(f"[MULTI-LOKASI] Baru {len(uniq_temas)} tema unik ({sorted(uniq_temas)}). Wajib minimal 3 lokasi berbeda.")
    if "grid" not in uniq_temas:
        issues.append("[GRID] Belum ada adegan tema='grid' (sertakan 1-2 adegan grid untuk penjelasan teknis/peta).")
    if not ada_selamat:
        issues.append("[PENUTUP] Belum ada Langkah(..., selamat=True).")
    return issues


def main():
    if len(sys.argv) < 2:
        print("Pemakaian: python3 cek_logika.py adegan.py")
        sys.exit(2)
    issues = cek_adegan(sys.argv[1])
    if not issues:
        print("[VALIDASI] OK — multi-lokasi, grid, penutup, dan aturan bersih terpenuhi.")
        sys.exit(0)
    print(f"[VALIDASI] Ditemukan {len(issues)} peringatan:")
    for msg in issues:
        print("  -", msg)
    sys.exit(1)


if __name__ == "__main__":
    main()
