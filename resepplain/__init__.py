"""resepplain - ubah takaran resep Indonesia, offline, tanpa dependensi."""
import re
from fractions import Fraction

SATUAN = {"sdm": ("ml", 15), "sdt": ("ml", 5), "gelas": ("ml", 240),
          "kg": ("gram", 1000), "ons": ("gram", 100), "liter": ("ml", 1000), "l": ("ml", 1000)}
POLA = re.compile(r"^\s*(\d+\s+\d+/\d+|\d+(?:[.,]\d+)?(?:\s*/\s*\d+)?)\s*([a-zA-Z]+)?\s+(.+?)\s*$")

def _angka(s):
    s = s.replace(",", ".").strip()
    if " " in s and "/" in s:
        utuh, pec = s.split(None, 1); return Fraction(int(utuh)) + Fraction(pec.replace(" ", ""))
    return Fraction(s.replace(" ", "")) if "/" in s else Fraction(s).limit_denominator(1000)

def _fmt(f):
    f = Fraction(f)
    if f.denominator == 1: return str(f.numerator)
    utuh, sisa = divmod(f.numerator, f.denominator)
    return f"{utuh} {sisa}/{f.denominator}" if utuh else f"{sisa}/{f.denominator}"

def parse_baris(baris):
    m = POLA.match(baris)
    if not m: return None
    jumlah, satuan, nama = _angka(m.group(1)), (m.group(2) or "").lower(), m.group(3).strip()
    return {"jumlah": jumlah, "satuan": satuan, "nama": nama}

def skala(teks, dari, ke):
    """Skala semua baris bahan dari porsi `dari` ke porsi `ke`."""
    faktor, hasil = Fraction(ke, dari), []
    for baris in teks.splitlines():
        p = parse_baris(baris)
        hasil.append(f"{_fmt(p['jumlah']*faktor)} {p['satuan']} {p['nama']}".replace("  ", " ").strip() if p else baris)
    return "\n".join(hasil)

def daftar_belanja(teks_list):
    """Gabung bahan sejenis+sesatuan dari beberapa resep (sdm/sdt/kg dinormalkan)."""
    total = {}
    for teks in teks_list:
        for baris in teks.splitlines():
            p = parse_baris(baris)
            if not p: continue
            jumlah, satuan = p["jumlah"], p["satuan"]
            if satuan in SATUAN:
                satuan, kali = SATUAN[satuan]; jumlah *= kali
            kunci = (p["nama"].lower(), satuan)
            total[kunci] = total.get(kunci, Fraction(0)) + jumlah
    return [f"{_fmt(j)} {s} {n}".replace("  ", " ").strip() for (n, s), j in sorted(total.items())]
