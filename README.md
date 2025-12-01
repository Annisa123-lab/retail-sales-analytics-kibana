# 🔎 Supermarket Sales Analysis Dashboard

> “Turning retail data into actionable insights” — analisis penjualan, operasional & kepuasan pelanggan dalam satu dashboard interaktif.

## 📌 Deskripsi Proyek
Dalam industri ritel modern, persaingan bisnis semakin ketat dan perilaku konsumen semakin dinamis. Walmart, sebagai salah satu perusahaan ritel terbesar di dunia, menghasilkan ribuan transaksi setiap hari dari berbagai cabang dan kategori produk. Setiap transaksi menyimpan data berharga — mulai dari profil pelanggan, jenis produk yang dibeli, waktu pembelian, hingga metode pembayaran yang digunakan.  

Proyek ini bertujuan untuk melakukan **analisis data penjualan Walmart** untuk memberikan insight yang berguna dalam meningkatkan penjualan, efisiensi operasional, dan kepuasan pelanggan. Hasil analisis akan divisualisasikan melalui dashboard interaktif.

Sumber referensi: [Pluang - Menelaah Masa Depan Walmart](https://pluang.com/akademi/berita-analisis/menelaah-masa-depan-walmart)

---

## 📊 Data
Dataset diambil dari kompetisi **Walmart Sales Forecasting di Kaggle** dan mencakup transaksi dari tiga cabang Walmart di Mandalay, Yangon, dan Naypyitaw. Dataset memiliki **17 kolom** dan **1000 baris**, meliputi informasi:

- Nomor invoice
- Cabang dan kota penjualan
- Jenis serta gender pelanggan
- Kategori produk
- Harga satuan, jumlah produk, VAT, total pembelian
- Tanggal dan waktu transaksi
- Metode pembayaran
- Harga pokok penjualan (COGS)
- Persentase margin kotor, gross income
- Rating pelanggan

Dataset ini memberikan gambaran menyeluruh mengenai perilaku penjualan, preferensi pelanggan, dan kinerja cabang Walmart.

📥 [Link Dataset](https://github.com/MohammedShehbazDamkar/Walmart-Sales-Data-Analysis--SQL-Project)

---

## 🛠️ Metode
1. **Pengambilan Data:** Data diambil dari PostgreSQL.
2. **Data Cleaning:** Meliputi penghapusan duplikat, handling missing value, dan normalisasi nama kolom.
3. **Validasi Data:** Menggunakan expectation di Python.
4. **Pipeline Otomatisasi:** Data diproses otomatis melalui Airflow dan diupload ke Elasticsearch.
5. **Visualisasi:** Dashboard interaktif dibuat menggunakan Kibana untuk eksplorasi dan insight.

---

## 🖥️ Teknologi dan Stack
- **Database & Query:** PostgreSQL
- **Pipeline & Orkestrasi:** Apache Airflow
- **Search & Analytics:** Elasticsearch
- **Visualisasi:** Kibana
- **Programming:** Python  
  - `pandas` → manipulasi dan analisis data  
  - `psycopg2` → koneksi PostgreSQL  
  - `elasticsearch-py` → upload data ke Elasticsearch

---

## 🚀 Output
Hasil proyek ini berupa **dashboard interaktif** yang menampilkan:

- Analisis penjualan per cabang dan kategori produk
- Tren penjualan harian dan bulanan
- Segmentasi pelanggan berdasarkan gender, jenis, dan rating
- Insight untuk meningkatkan penjualan dan efisiensi operasional

---

## 🔍 Insight Sementara
- Produk dengan penjualan tinggi di cabang tertentu bisa menjadi fokus promosi.
- Metode pembayaran tertentu lebih populer di kota tertentu.
- Rating pelanggan dapat dikaitkan dengan margin kotor dan kategori produk.

---