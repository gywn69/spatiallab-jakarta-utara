# Validasi rilis sesuai rubrik
17 Desember 2026

## Lulus pengujian otomatis
- Struktur statis: ID DOM unik, referensi aset, root index.html dan .nojekyll.
- Data kanonik dan cache identik dengan rilis sebelumnya: 17.321 jalan, 1.043 fitur transit, 18 poligon genangan, 1 batas kota.
- Boot menggunakan parser dan source OpenLayers asli dengan DOM/map stand-in: panel Layer & legenda terbuka pada desktop, 6 kelompok layer memiliki simbol, tanpa legenda ganda saat drawer terbuka.
- Klik tombol jarak/luas: callback Draw dengan geometri nyata menghasilkan ukuran geodesik. 
- Popup dan pencarian nama jalan, ASMI, dan Jl. Raya Cilincing.
- Query: 181 fitur beririsan dan 862 tidak beririsan; hasil kosong menonaktifkan ekspor.
- Clip: pemotongan MultiPoint mempertahankan koordinat di dalam poligon, membuang koordinat di luar, tidak mengubah input; hasil seluruh area memuat 1.043 fitur.
- Network: 48.453 node, 57.799 edge; snap, isochrone, routing dan lazy worker.
- Sumber data seluruh layer: Jakarta Satu, sesuai konfirmasi pemilik proyek; tautan geoportal resmi tersedia pada dialog informasi, footer, dan README.

## Uji penerimaan setelah publikasi
Rendering browser aktual, koneksi tile Esri, keluaran file unduhan dari browser, dan layout pada perangkat nyata belum dapat diuji di lingkungan ini. Buka GitHub Pages dan jalankan panduan pada GUIDELINE_CHECKLIST.md. Tidak ada klaim bahwa deployment telah dilakukan.

Fitur clip terbatas pada koordinat titik/MultiPoint transportasi; bukan clip garis atau poligon.
