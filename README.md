# Simulator Arsitektur NVIDIA Grace (GB10): Unified Memory vs NUMA 2-Domain

Proyek UAS Tahap 2 — Mata Kuliah **INF-1316 Organisasi dan Arsitektur Komputer**  
Program Studi Informatika — Institut Teknologi Sains Bandung (ITSB) | Kelompok 4

## Deskripsi
Simulator berbasis Python (`SimPy`) ini memodelkan perbandingan kinerja latensi akses memori rata-rata antara **Memori Seragam (*Unified Memory* via NVLink-C2C)** pada arsitektur **NVIDIA Grace Blackwell GB10** melawan arsitektur pembanding **NUMA Dua Domain** (*cross-domain memory access penalty*).

## Cara Menjalankan Simulator
1. Install dependensi:
   ```bash
   pip install -r requirements.txt
   ```
2. Jalankan seluruh eksperimen dan buat grafik hasil:
   ```bash
   python run_all.py
   ```
3. Jalankan pengujian unit (*unit test*):
   ```bash
   pytest
   ```

## Sumber Parameter Teknis
- **NVIDIA Grace CPU Superchip Architecture Whitepaper** (Konfigurasi 20-Core ARMv9.2, Cache L1/L2/L3, dan NVLink-C2C).
- **NVIDIA GB10 Technical Brief** (128 GB LPDDR5X Unified Memory, lebar bus 256-bit).
