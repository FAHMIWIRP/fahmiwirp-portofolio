# Portofolio Fahmi

Situs portofolio statis: https://www.fahmiwirp.my.id

Web developer dan Pawn (SA-MP / Open.MP) developer. Dibangun dengan HTML, CSS, dan JavaScript biasa, tanpa dependensi CDN.

## Struktur

| Path | Isi |
|---|---|
| `index.html` | Halaman utama (diedit manual) |
| `projects.json` | Data semua proyek (sumber tunggal) |
| `build.py` | Membuat ulang halaman proyek, `404.html`, `sitemap.xml`, dan daftar proyek di `index.html` |
| `assets/style.css`, `assets/app.js` | Gaya dan skrip |
| `assets/icons.svg` | Sprite ikon |
| `assets/fonts/` | Font DM Sans dan Space Grotesk (self-host, lisensi OFL) |

## Menambah atau mengubah proyek

1. Edit `projects.json`. Isi `challenge`, `solution`, `result` bila sudah ada; bagian yang kosong otomatis disembunyikan.
2. Letakkan screenshot di `projects/<slug>/` (disarankan WebP, lebar maksimal 1200 px) lalu daftarkan di `screenshots` beserta `alt`.
3. Set `indexable` ke `true` bila halaman sudah berisi cukup detail.
4. Jalankan `python build.py` (opsional: `pip install pillow` agar ukuran gambar terisi otomatis).

## Menjalankan lokal

```
python -m http.server 8000
```

Buka http://localhost:8000. Tidak ada langkah instalasi lain.

## Catatan

- Technical Notes disembunyikan sampai ada tulisan; petunjuk mengaktifkannya ada di komentar HTML pada `index.html`.
- `yareu.jpeg` dan `logofahmi.png` dipertahankan agar tautan lama tidak rusak, tetapi tidak lagi dipakai oleh halaman.
- Perbarui `site_updated` di `projects.json` setiap kali isi halaman utama berubah.

## Kontak

- GitHub: https://github.com/FAHMIWIRP
- Email: fahmiwirp@gmail.com
