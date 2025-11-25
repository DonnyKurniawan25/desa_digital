# 🏘️ Website Desa Digital

<div align="center">

![Django](https://img.shields.io/badge/Django-5.0-green.svg)
![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Website Resmi Desa dengan Backend Custom dan Menu Dinamis**

[Demo](#demo) • [Fitur](#-fitur-utama) • [Instalasi](#-instalasi) • [Dokumentasi](#-dokumentasi) • [Deploy](#-deployment)

</div>

---

## 📖 Tentang Project

Website Desa Digital adalah sistem informasi desa berbasis Django yang modern, lengkap dengan backend custom (tidak menggunakan Django Admin) dan sistem menu dinamis yang dapat diatur urutannya dengan drag-and-drop.

### ✨ Highlights

- ✅ **Custom Backend** - Interface admin yang user-friendly, 100% custom
- ✅ **Menu Dinamis** - Drag-and-drop untuk atur urutan menu
- ✅ **Rich Text Editor** - CKEditor untuk content management
- ✅ **Responsive Design** - Mobile-friendly dengan design modern
- ✅ **Data Lengkap** - Sudah include dummy data untuk testing

---

## 🎯 Fitur Utama

### Backend Management

| Fitur | Deskripsi |
|-------|-----------|
| 🔐 **Authentication** | Login/Logout system dengan custom design |
| 📊 **Dashboard** | Statistik website dan quick actions |
| 📋 **Menu Manager** | CRUD menu dengan drag-and-drop ordering |
| 📝 **Content Editor** | Rich text editor (CKEditor) untuk halaman |
| 📰 **News Manager** | Kelola berita, pengumuman, dan agenda |
| 🖼️ **Gallery Manager** | Upload dan kelola foto dengan kategori |
| ⚙️ **Profile Settings** | Kelola info desa, logo, visi/misi, social media |

### Frontend Features

- 🎨 **Modern Design** - Gradient backgrounds, smooth animations
- 📱 **Responsive Layout** - Optimized untuk semua device
- 🔄 **Dynamic Navigation** - Menu dari database yang bisa diatur
- 🎴 **Card-Based UI** - Clean dan modern card layouts
- 🖼️ **Image Gallery** - Grid layout dengan filter kategori
- 📑 **News Section** - Berita dengan kategori dan sharing buttons

---

## 🛠️ Teknologi

**Backend:**
- Django 5.0
- SQLite (Development) / MySQL/PostgreSQL (Production)
- Python 3.10+

**Frontend:**
- HTML5, CSS3, JavaScript
- Font Awesome Icons
- Google Fonts (Poppins)
- CKEditor 5
- SortableJS

**Deployment:**
- Support untuk shared hosting (cPanel)
- Environment-based configuration

---

## 📦 Instalasi

### Prerequisites

```bash
Python 3.10+
pip (Python package manager)
Virtual environment (recommended)
```

### Quick Start

1. **Clone Repository**
```bash
git clone https://github.com/yourusername/desa-digital.git
cd desa-digital
```

2. **Buat Virtual Environment**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Install Dependencies**
```bash
pip install -r requirements.txt
```

4. **Setup Database**
```bash
python manage.py migrate
```

5. **Populate Dummy Data**
```bash
python manage.py populate_dummy
```

6. **Run Development Server**
```bash
python manage.py runserver
```

7. **Akses Website**
- Frontend: http://localhost:8000/
- Backend: http://localhost:8000/backend/
- Login: `admin` / `admin123`

---

## 📂 Struktur Project

```
desa_digital/
├── config/                 # Project configuration
│   ├── settings.py        # Development settings
│   ├── settings_prod.py   # Production settings
│   ├── urls.py
│   └── wsgi.py
├── core/                  # Database models
│   ├── models.py
│   ├── admin.py
│   └── management/
│       └── commands/
│           └── populate_dummy.py
├── backend/               # Custom admin interface
│   ├── views.py
│   ├── urls.py
│   └── templates/backend/
├── frontend/              # Public website
│   ├── views.py
│   ├── urls.py
│   └── templates/frontend/
├── templates/             # HTML templates
├── static/                # Static files (CSS, JS)
├── media/                 # User uploads
├── requirements.txt       # Python dependencies
└── manage.py
```

---

## 📚 Dokumentasi

### Backend Management

#### Login ke Backend

1. Buka http://localhost:8000/backend/
2. Login dengan credentials:
   - Username: `admin`
   - Password: `admin123`

#### Mengelola Menu

1. **Tambah Menu Baru**
   - Masuk ke Menu Management
   - Klik "Tambah Menu"
   - Isi nama menu dan icon (opsional)
   - Pilih parent menu jika submenu

2. **Atur Urutan Menu**
   - Drag & drop menu untuk ubah urutan
   - Perubahan tersimpan otomatis

3. **Edit/Hapus Menu**
   - Gunakan tombol edit/delete pada setiap menu

#### Mengelola Konten

1. Masuk ke Content Management
2. Pilih menu untuk buat konten
3. Gunakan rich text editor untuk menulis
4. Upload featured image (opsional)
5. Isi meta description untuk SEO
6. Save dengan status Published/Draft

#### Upload Gallery

1. Masuk ke Gallery Management
2. Klik "Upload Gambar"
3. Pilih file gambar
4. Isi judul dan kategori
5. Upload

#### Kelola Berita

1. Masuk ke News Management
2. Klik "Tambah Berita"
3. Isi judul dan konten dengan rich text editor
4. Pilih kategori (Berita/Pengumuman/Agenda)
5. Upload featured image
6. Publish

### Kustomisasi

#### Update Logo dan Profil Desa

1. Masuk ke Profile Settings
2. Upload logo desa
3. Edit informasi: nama, alamat, kontak
4. Update visi, misi, sejarah
5. Tambahkan social media links
6. Save changes

#### Ubah Warna Theme

Edit `static/css/frontend.css`:

```css
:root {
    --primary-color: #4F46E5;      /* Ganti dengan warna pilihan */
    --secondary-color: #06B6D4;
    --gradient-1: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}
```

---

## 🚀 Deployment

### Deployment ke Shared Hosting (cPanel)

#### 1. Persiapan File

```bash
# Buat .env file
cp .env.example .env

# Edit .env dengan data production
```

#### 2. Upload ke Server

1. Compress project (exclude venv, db.sqlite3, media)
2. Upload via FTP/cPanel File Manager
3. Extract di server

#### 3. Setup di cPanel

1. **Buat Python App** (jika support)
   - Python version: 3.10+
   - Application root: `/home/username/desa_digital`
   - Application URL: `/`

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Setup Database**
   - Buat MySQL database via cPanel
   - Update `.env` dengan credentials database

4. **Run Migrations**
```bash
python manage.py migrate
python manage.py collectstatic --noinput
```

5. **Create Superuser** (jika belum ada)
```bash
python manage.py createsuperuser
```

#### 4. Configuration

File `.htaccess` untuk shared hosting sudah disediakan.

**Environment Variables** (`.env`):
```
DJANGO_ENV=production
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

DB_ENGINE=django.db.backends.mysql
DB_NAME=your_db_name
DB_USER=your_db_user
DB_PASSWORD=your_db_password
DB_HOST=localhost
DB_PORT=3306
```

---

## 🔧 Development

### Local Development

```bash
# Gunakan settings default (development)
python manage.py runserver
```

### Production Testing

```bash
# Test dengan production settings
python manage.py runserver --settings=config.settings_prod
```

### Management Commands

```bash
# Populate dummy data
python manage.py populate_dummy

# Create superuser
python manage.py createsuperuser

# Collect static files
python manage.py collectstatic

# Make migrations
python manage.py makemigrations
python manage.py migrate
```

---

## 🐛 Troubleshooting

### Static Files tidak muncul

```bash
python manage.py collectstatic --clear
python manage.py collectstatic
```

### Database Error

```bash
# Reset database (WARNING: data akan hilang)
python manage.py flush
python manage.py migrate
python manage.py populate_dummy
```

### Permission Error di Shared Hosting

```bash
# Set permission folder
chmod 755 media/
chmod 755 static/
chmod 644 db.sqlite3  # jika pakai SQLite
```

---

## 📝 TODO / Roadmap

- [ ] Implementasi pencarian konten
- [ ] Export data ke PDF
- [ ] Email notifications
- [ ] User roles & permissions
- [ ] API endpoints untuk mobile app
- [ ] Multi-language support
- [ ] Advanced analytics

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` file for more information.

---

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/yourusername/desa-digital](https://github.com/yourusername/desa-digital)

---

## 🙏 Acknowledgments

- [Django](https://www.djangoproject.com/)
- [Font Awesome](https://fontawesome.com/)
- [Google Fonts](https://fonts.google.com/)
- [CKEditor](https://ckeditor.com/)
- [SortableJS](https://sortablejs.github.io/Sortable/)

---

<div align="center">

**Made with ❤️ for Indonesian Villages**

⭐ Star this repo if you find it helpful!

</div>
