# SpatialLab — Genangan & Mobilitas Jakarta Utara

WebGIS interaktif untuk menganalisis paparan genangan berulang, aksesibilitas transportasi, dan konektivitas jaringan jalan di Jakarta Utara melalui visualisasi dan analisis spasial berbasis web.

![Pratinjau data spasial Jakarta Utara](data/fast/preview.webp)

*Pratinjau peta dari data proyek, bukan tangkapan layar antarmuka.*

## Gambaran umum

SpatialLab mengintegrasikan poligon genangan berulang, jaringan jalan, titik transportasi, dan batas administrasi untuk mengeksplorasi paparan infrastruktur serta perubahan konektivitas dalam skenario gangguan genangan. Peta ini merupakan sarana analisis eksploratif, bukan peta banjir real-time atau layanan navigasi.

## Data spasial

| Layer | Geometri | Jumlah fitur |
|---|---|---:|
| Batas Kota Jakarta Utara | MultiPolygon | 1 |
| Genangan berulang | MultiPolygon | 18 |
| Jaringan jalan | MultiLineString | 17.321 |
| Titik transportasi | MultiPoint | 1.043 |

Sumber keempat layer: **[Jakarta Satu](https://jakartasatu.jakarta.go.id/geoportal)**, geoportal Pemerintah Provinsi DKI Jakarta, sesuai konfirmasi pemilik proyek. Nama dataset resmi per layer dan periode pengamatan spesifik belum tercantum dalam arsip. Peta dasar daring: Esri; atribusi tersedia pada peta.

## Ringkasan hasil analisis

- Panjang jaringan jalan beririsan dengan union genangan: **340,49 km**.
- Fitur transportasi beririsan dengan genangan: **181 dari 1.043**.
- Analisis skenario membandingkan jaringan normal dengan jaringan yang mengeluarkan sisi beririsan genangan.

## Fitur WebGIS

| Fitur | Akses |
|---|---|
| Judul dan abstrak | Header dan tombol informasi |
| Daftar layer dan legenda | Panel Layer & legenda terbuka saat awal pada desktop; kontrol per layer dan simbol kelas |
| Pencarian atribut | Kolom pencarian jalan, transportasi, dan genangan |
| Popup atribut | Klik fitur pada peta |
| Pengukuran jarak dan luas | Tombol Jarak dan Luas pada toolbar |
| Peta dasar dan skala | Panel Layer dan scale bar |
| Filter, label, clustering, highlight | Panel Layer |
| Geolokasi | Tombol lokasi perangkat dengan izin pengguna |
| Overlay paparan | Panel Paparan |
| Buffer, query, clip titik | Panel Analisis |
| Kepadatan relatif | Panel Analisis |
| Jangkauan jaringan | Panel Akses |
| Alternatif rute | Panel Rute |
| Ekspor hasil | CSV dan GeoJSON pada panel analisis |

## Metode dan batasan

- Irisan spasial sumber menggunakan EPSG:32748 (UTM zona 48S). Panjang irisan dihitung terhadap union poligon genangan; hotspot yang tumpang tindih tidak boleh dijumlahkan untuk memperoleh total union.
- Pengelompokan kecamatan menggunakan atribut jalan, bukan clip terhadap batas kecamatan. Filter frekuensi genangan adalah filter visual, bukan penghitungan ulang skenario jaringan.
- Jaringan menggunakan graf dua arah, kecepatan tetap, snapping maksimum 300 m, dan penghapusan sisi beririsan genangan pada skenario gangguan. Pembatasan arah, belokan, akses, lalu lintas, dan penutupan aktual tidak divalidasi.
- Jangkauan dihitung sebagai panjang garis jaringan terjangkau. Buffer menunjukkan jarak lurus geodesik; heatmap menunjukkan kepadatan relatif, bukan probabilitas. Clip transportasi mempertahankan koordinat titik di dalam poligon gambar dan dapat diekspor sebagai GeoJSON serta CSV per fitur.
- Statistik kanonik dipertahankan. Geometri tampilan/ekspor dibulatkan dan tidak boleh dipakai untuk merekonstruksi tepat statistik penuh. Titik transportasi adalah fitur tercatat, bukan jumlah fasilitas fisik unik.

## Teknologi

QGIS/qgis2web (basis ekspor awal), OpenLayers, HTML, CSS, JavaScript, Web Worker, GeoJSON, TopoJSON, dan WebP. Seluruh data inti dan pustaka OpenLayers tersedia lokal; basemap Esri memerlukan internet. Tidak memerlukan backend, npm, atau API key.

## Menjalankan secara lokal

Ekstrak ZIP dan jalankan `START_SPATIALLAB.bat` (Windows), atau jalankan dari folder yang memuat `index.html`:

```sh
python -m http.server 8000
```

Buka http://localhost:8000/. Jangan membuka `index.html` langsung melalui protokol file. Esri Light Gray aktif secara default; gunakan parameter `?basemap=none` untuk preview tanpa koneksi basemap eksternal.

## Publikasi GitHub Pages

1. Buat repositori publik pada akun mahasiswa, misalnya `spatiallab-jakarta-utara`.
2. Unggah seluruh isi folder hasil ekstrak ke root repo (bukan ZIP atau folder pembungkus). Pastikan `index.html` dan `.nojekyll` berada di root. Disarankan memakai Git atau GitHub Desktop karena paket memiliki banyak aset statis.
3. Aktifkan Settings → Pages → Deploy from a branch → main → /(root).
4. Buka URL GitHub Pages yang dihasilkan, uji semua fitur, dan tambahkan URL pada bagian Website repo.
5. Isi description repo sesuai ringkasan di awal README.

Lihat [panduan pengumpulan](GUIDELINE_CHECKLIST.md) untuk checklist akhir.

## Struktur

```
index.html              # Antarmuka WebGIS
style.css               # Tata letak responsif
app.js                  # Peta dan interaksi
src/                    # Modul, algoritma jaringan, ekspor
resources/              # Pustaka OpenLayers lokal
data/                   # Data, statistik, topologi, cache visual
.nojekyll               # Publikasi statis GitHub Pages
```

## Validasi

Pemeriksaan statis, integritas data, geometri, indeks pencarian, query, dan logika jaringan telah lulus. Uji penerimaan browser aktual dan koneksi tile Esri tetap perlu dilakukan setelah deployment.
