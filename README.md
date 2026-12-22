# resepplain

Skala porsi resep dan daftar belanja gabungan, offline, tanpa dependensi.

## Pakai

```bash
pip install resepplain
printf "2 sdm gula\n1/2 sdt garam\n" | resepplain skala 2 4
printf "1 kg beras\n500 gram beras\n" | resepplain belanja
```

Satuan sdm, sdt, gelas, kg, ons, dan liter dinormalkan otomatis saat daftar belanja digabung. Pecahan tetap rapi: 1/2 yang digandakan jadi 1, bukan 0.999999.

MIT License.
