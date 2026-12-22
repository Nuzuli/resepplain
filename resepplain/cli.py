"""CLI resepplain."""
import argparse, sys
from . import skala, daftar_belanja

def main(argv=None):
    p = argparse.ArgumentParser(prog="resepplain", description="Skala porsi resep Indonesia, offline.")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("skala", help="Ubah takaran dari porsi asal ke porsi tujuan")
    s.add_argument("dari", type=int); s.add_argument("ke", type=int)
    b = sub.add_parser("belanja", help="Gabung daftar belanja dari stdin")
    a = p.parse_args(argv)
    teks = sys.stdin.read()
    if a.cmd == "skala":
        print(skala(teks, a.dari, a.ke))
    else:
        print("\n".join(daftar_belanja([teks])))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
