import unittest
from resepplain import parse_baris, skala, daftar_belanja
class T(unittest.TestCase):
    def test_parse_pecahan(self): self.assertEqual(str(parse_baris("1/2 sdt garam")["jumlah"]), "1/2")
    def test_parse_campuran(self): self.assertEqual(str(parse_baris("1 1/2 gelas santan")["jumlah"]), "3/2")
    def test_skala(self): self.assertIn("4 sdm gula", skala("2 sdm gula", 2, 4))
    def test_skala_pecahan(self): self.assertIn("1 sdt garam", skala("1/2 sdt garam", 2, 4))
    def test_baris_biasa_utuh(self): self.assertIn("Secukupnya merica", skala("Secukupnya merica", 2, 4))
    def test_belanja_normalisasi(self):
        hasil = daftar_belanja(["1 kg beras", "500 gram beras", "2 sdm minyak", "1 sdt minyak"])
        self.assertIn("1500 gram beras", hasil); self.assertIn("35 ml minyak", hasil)
if __name__ == "__main__": unittest.main()
