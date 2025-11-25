# ⚠️ PENTING: Cara Isi Form Python App

Saat setup Python App di cPanel, isi EXACT seperti ini:

---

## 📋 Field-by-Field Guide

### 1. Python version
**Isi:** `3.10` atau `3.11`
- Pilih dari dropdown
- Ambil versi TERTINGGI yang tersedia
- ⛔ JANGAN pilih Python 2.7.x

### 2. Application root ⭐ MANDATORY
**Isi:** `desa_digital`

**Penjelasan:**
- Ini nama folder project Anda
- Sesuaikan dengan nama folder yang diupload
- Bisa juga full path: `/home/cpanel_username/desa_digital`

**Cek nama folder:**
1. File Manager → `/home/username/`
2. Lihat nama folder yang berisi project
3. Copy EXACT nama folder tersebut

### 3. Application URL
**Isi:** Pilih dari dropdown

**Pilihan:**
- Untuk domain utama: pilih `yourdomain.com`
- Untuk subdomain: pilih `sub.yourdomain.com`
- Path: biarkan `/` (root)

**Contoh:**
- `balesourcecode.com` (seperti di screenshot)
- `desa.namadomain.com`

### 4. Application startup file
**Isi:** `passenger_wsgi.py`

⚠️ **HARUS EXACT:**
- Huruf kecil semua
- Tidak ada spasi
- Extension `.py`
- File ini sudah ada di project Anda

### 5. Application Entry point
**Isi:** `application`

⚠️ **HARUS EXACT:**
- Huruf kecil semua "application"
- BUKAN "Application" atau "app"
- Ini nama variable di passenger_wsgi.py

### 6. Environment variables
**Isi:** Kosongkan / Skip

**Penjelasan:**
- Tidak wajib diisi
- Lebih mudah pakai file `.env`
- Jika ingin isi di sini, klik "ADD VARIABLE"

---

## ✅ Contoh Lengkap

```
┌─────────────────────────────────────────────┐
│ Python version: 3.10                        │
│                                             │
│ Application root: desa_digital              │
│ (It is a physical address to your          │
│  application on a server...)                │
│                                             │
│ Application URL: namadomain.com [▼]         │
│                                             │
│ Application startup file: passenger_wsgi.py │
│                                             │
│ Application Entry point: application        │
│ (Setup wsgi callable object for your        │
│  application)                               │
│                                             │
│ Environment variables:                      │
│ [+ ADD VARIABLE]                           │
│                                             │
│         [CANCEL]         [CREATE]           │
└─────────────────────────────────────────────┘
```

---

## ❌ Kesalahan Umum

### Error: "Application root tidak ditemukan"
**Penyebab:** Nama folder salah
**Solusi:** 
- Cek di File Manager
- Copy EXACT nama folder
- Case-sensitive (huruf besar/kecil harus sama)

### Error: "Startup file tidak ditemukan"
**Penyebab:** Salah ketik nama file
**Solusi:**
- Harus `passenger_wsgi.py` (EXACT)
- Cek file ada di root folder project

### Error: "Entry point error"
**Penyebab:** Entry point salah
**Solusi:**
- Harus lowercase: `application`
- BUKAN: "Application", "app", "passenger_wsgi"

### Error: "Python version tidak tersedia"
**Penyebab:** Hosting tidak support Python 3.10+
**Solusi:**
- Hubungi hosting support
- Request install Python 3.10 atau lebih baru
- Atau upgrade hosting package

---

## 🚀 Setelah Klik CREATE

1. **Tunggu proses** (30 detik - 2 menit)

2. **Aplikasi akan muncul** di list dengan status:
   - ✅ Running (hijau) = sukses
   - ⚠️ Error (merah) = ada masalah

3. **Virtual Environment dibuat otomatis**:
   ```
   Path: /home/username/virtualenv/desa_digital/3.10/
   ```

4. **Command untuk activate:**
   ```bash
   source /home/username/virtualenv/desa_digital/3.10/bin/activate
   ```

5. **Tombol yang tersedia:**
   - ✏️ Edit - ubah konfigurasi
   - 🔄 Restart - restart aplikasi
   - 🗑️ Remove - hapus aplikasi

---

## 📝 Notes

- Save screenshot form sebelum klik CREATE
- Catat virtual environment path yang muncul
- Jika error, klik CANCEL dan buat ulang
- Bisa edit konfigurasi kapan saja via Edit button

---

**Sudah isi form dengan benar? Klik CREATE!** ✅
