# Checklist rubrik tugas WebGIS — SpatialLab
17 Desember 2026

Judul: **SpatialLab | Genangan & Mobilitas Jakarta Utara**

| Ketentuan panduan | Implementasi | Status |
|---|---|---|
| QGIS 3.x dan qgis2web (OpenLayers/Leaflet) | WebGIS berbasis hasil ekspor qgis2web sesuai konfirmasi pemilik proyek | Basis dikonfirmasi |
| 1 layer titik | Transportasi: 1.043 fitur MultiPoint | Data tervalidasi |
| 1 layer garis | Jaringan jalan: 17.321 fitur MultiLineString | Data tervalidasi |
| 1 layer poligon | Genangan berulang: 18 MultiPolygon; batas kota: 1 MultiPolygon | Data tervalidasi |
| Akuisisi dari geoportal instansi via QGIS | Jakarta Satu — geoportal Pemprov DKI Jakarta, dikonfirmasi pemilik proyek | Portal teridentifikasi; metadata detail dataset belum tersedia |
| Isu dan wilayah studi tunggal | Paparan genangan berulang dan mobilitas di Jakarta Utara | Tersedia |
| Judul di tab/peta dan abstrak | Header dan dialog informasi | Tersedia |
| Daftar layer + legenda expanded | Panel Layer & legenda expanded pada desktop; kontrol dan simbol per kelas dalam satu panel | Tersedia |
| Ukur jarak dan luas | Tombol Jarak/Luas langsung pada toolbar, draw interaction dan hasil m/m² | Tersedia; cek browser |
| Popup atribut | Klik fitur; alias bahasa Indonesia; popup lengkap dan panel inspeksi | Tersedia; logic search/pick lulus |
| Pencarian | Nama jalan, titik transportasi, lokasi genangan | Logic lulus |
| Scale bar | OpenLayers ScaleLine metrik, label kontras di footer | Tersedia; cek browser |
| Basemap | Esri Light Gray (default publik dan preview), Street, Imagery; mode offline | Tersedia; tile perlu tes jaringan |
| Fitur tambahan | Hover, geolokasi berizin, filter visual, label, clustering | Tersedia; cek browser |
| Widget analisis | Overlay paparan, buffer, query, clip titik, kepadatan, jangkauan jaringan, alternatif rute | Logic query/graph lulus; cek browser |
| Repositori publik, root index.html | ZIP siap diekstrak, index.html dan .nojekyll di root | Struktur tervalidasi; belum upload |
| GitHub Pages | Deploy dari main → /(root) | Belum dilakukan |
| Pengumpulan EMAS 3 | Judul, sumber data terverifikasi, URL Pages publik | Setelah sumber/deployment lengkap |

Catatan: “tersedia” berarti implementasi ada; bukan klaim semua interaksi telah lolos browser.

## Bukti sumber data yang wajib dilengkapi
Sumber seluruh layer: [Jakarta Satu](https://jakartasatu.jakarta.go.id/geoportal), Pemerintah Provinsi DKI Jakarta (konfirmasi pemilik proyek). Nama dataset resmi dan periode pengamatan dapat dilengkapi jika tersedia.

| Layer | Geometri | Nama dataset resmi | Instansi | URL dataset/layanan geoportal | Periode data / tanggal unduh |
|---|---|---|---|---|---|
| Batas kota | Poligon | Belum tercatat | Pemprov DKI Jakarta (portal) | https://jakartasatu.jakarta.go.id/geoportal | Belum tercatat |
| Genangan berulang | Poligon | Belum tercatat | Pemprov DKI Jakarta (portal) | https://jakartasatu.jakarta.go.id/geoportal | Belum tercatat |
| Jaringan jalan | Garis | Belum tercatat | Pemprov DKI Jakarta (portal) | https://jakartasatu.jakarta.go.id/geoportal | Belum tercatat |
| Transportasi | Titik | Belum tercatat | Pemprov DKI Jakarta (portal) | https://jakartasatu.jakarta.go.id/geoportal | Belum tercatat |

Lengkapi informasi dari sumber asli yang digunakan pada proyek.

## Tes penerimaan sebelum submit
1. Buka preview. Pastikan title tab/header dan abstrak benar, peta tidak blank.
2. Buka Layer: toggle empat layer, periksa legenda kelas, pilih Esri Light Gray; jika tidak ada jaringan gunakan offline dan verifikasi basemap saat online.
3. Klik titik, jalan, poligon; periksa atribut. Cari ASMI dan Jl. Raya Cilincing.
4. Klik Jarak dan Luas langsung dari toolbar, gambar garis/poligon; periksa satuan dan hasil.
5. Jalankan query exposed: 181 / 1.043; clear: 862 / 1.043. Unduh CSV/GeoJSON. Query nama ASMI.
6. Uji buffer 500 m, clip titik dengan poligon, Akses, Rute, hotspot, filter/label/cluster; pastikan tool tidak mengubah statistik dasar.
7. Buka ukuran layar mobile; periksa panel, legenda, search dan scale bar.
8. Publikasikan: buat repo publik dengan nama tema singkat pada akun mahasiswa, unggah seluruh isi ZIP WebGIS di root repo; Settings → Pages → Deploy from a branch → main → /(root). Jangan unggah ZIP mentah.
9. Buka URL Pages dari jendela privat. Cek asset, worker dan semua fungsi termasuk URL subpath repo.
10. Kirim judul, sumber data sebenarnya, dan URL Pages yang sudah diuji ke EMAS 3.

Contoh nama repo: `spatiallab-jakarta-utara` (bukan nama akun yang sebenarnya).
