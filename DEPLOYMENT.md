# 🚀 Panduan Deployment ke Shared Hosting

Panduan lengkap untuk deploy website Desa Digital ke shared hosting (cPanel).

---

## 📋 Persiapan

### Requirements Shared Hosting

- ✅ Python 3.10 atau lebih baru
- ✅ MySQL Database
- ✅ SSH Access (opsional tapi recommended)
- ✅ cPanel dengan Python App selector
- ✅ Min 512MB RAM

### File yang Perlu Disiapkan

1. `.env` file dengan konfigurasi production
2. Database MySQL yang sudah dibuat di cPanel
3. Project files (tanpa venv dan db.sqlite3)

---

## 📦 Step 1: Persiapan File

### 1.1 Buat File .env

Copy `.env.example` ke `.env`:

```bash
cp .env.example .env
```

Edit `.env` dengan konfigurasi production:

```env
# Django Settings
DJANGO_ENV=production
SECRET_KEY=GENERATE-RANDOM-SECRET-KEY-HERE
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com

# Database Settings MySQL
DB_ENGINE=django.db.backends.mysql
DB_NAME=username_desadigital
DB_USER=username_dbuser
DB_PASSWORD=your_secure_password
DB_HOST=localhost
DB_PORT=3306

# Email Settings (opsional)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@yourdomain.com
```

**Generate Secret Key:**
```python
# Run Python shell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 1.2 Compress Project

**Windows:**
```bash
# Exclude venv, db.sqlite3, dan __pycache__
tar -czf desa_digital.tar.gz --exclude=venv --exclude=db.sqlite3 --exclude=__pycache__ --exclude=*.pyc .
```

**Atau zip manual** dan exclude folder:
- `venv/`
- `db.sqlite3`
- `__pycache__/`
- `*.pyc`
- `media/` (jika ada file besar)

---

## 🗄️ Step 2: Setup Database di cPanel

### 2.1 Buat MySQL Database

1. Login ke **cPanel**
2. Cari **MySQL Databases**
3. **Create Database**:
   - Database Name: `desadigital`
   - Click "Create Database"

4. **Create Database User**:
   - Username: `dbuser`
   - Password: [generate strong password]
   - Click "Create User"

5. **Add User to Database**:
   - Select User: `dbuser`
   - Select Database: `desadigital`
   - Check **ALL PRIVILEGES**
   - Click "Make Changes"

6. **Catat credentials**:
   ```
   Database: username_desadigital
   User: username_dbuser
   Password: [password yang dibuat]
   Host: localhost
   ```

---

## 📤 Step 3: Upload Files ke Server

### Via FTP (FileZilla)

1. **Connect FTP**:
   - Host: ftp.yourdomain.com
   - Username: [cPanel username]
   - Password: [cPanel password]
   - Port: 21

2. **Navigate** ke folder `/home/username/`

3. **Upload** file `desa_digital.tar.gz`

4. **Extract via cPanel File Manager**:
   - Right click → Extract

### Via cPanel File Manager

1. Login cPanel
2. **File Manager** → `/home/username/`
3. Click **Upload**
4. Upload `desa_digital.tar.gz`
5. Right click file → **Extract**

---

## 🐍 Step 4: Setup Python Environment

### 4.1 Setup Python Application (cPanel)

1. Di cPanel, cari **Setup Python App**

2. **Create Application** - Klik tombol "CREATE APPLICATION"

3. **Isi Form dengan TELITI:**

   ![Python App Setup Form](file:///C:/Users/Nevan/.gemini/antigravity/brain/382578eb-073e-475b-90c1-97be839e36bb/uploaded_image_1764078079393.png)

   | Field | Value | Keterangan |
   |-------|-------|------------|
   | **Python version** | `3.10` atau `3.11` | Pilih versi tertinggi yang tersedia. JANGAN pilih 2.7.x |
   | **Application root** | `desa_digital` | Nama folder project (MANDATORY) |
   | **Application URL** | Pilih domain dari dropdown | Contoh: `yourdomain.com` atau subdomain |
   | **Application startup file** | `passenger_wsgi.py` | EXACT - case sensitive |
   | **Application Entry point** | `application` | Lowercase - jangan diubah |

4. **Environment Variables** (Opsional):
   - Bisa skip - lebih mudah pakai `.env` file
   - Klik "ADD VARIABLE" jika ingin set di sini

5. Klik **CREATE** (tombol biru)

**Contoh Lengkap:**
```
Python version: 3.10
Application root: desa_digital
Application URL: balesourcecode.com (atau domain Anda)
Application startup file: passenger_wsgi.py
Application Entry point: application
Environment variables: (kosongkan)
```

6. **Tunggu proses selesai**

7. **Virtual Environment Path** akan muncul, catat:
   ```
   /home/username/virtualenv/desa_digital/3.10/bin/activate
   ```

### 4.2 Activate Virtual Environment

cPanel akan create virtual environment otomatis. Note the path:
```
/home/username/virtualenv/desa_digital/
```

### 4.3 Install Dependencies

**Via SSH** (recommended):

```bash
# Connect SSH
ssh username@yourdomain.com

# Navigate to project
cd ~/desa_digital

# Activate venv
source ~/virtualenv/desa_digital/bin/activate

# Install requirements
pip install -r requirements.txt

# Install mysqlclient dependencies (jika error)
pip install mysqlclient
```

**Via cPanel Terminal** (jika SSH tidak tersedia):

1. Open **Terminal** di cPanel
2. Run commands di atas

---

## ⚙️ Step 5: Django Configuration

### 5.1 Run Migrations

```bash
# Activate venv jika belum
source ~/virtualenv/desa_digital/bin/activate

# Navigate to project
cd ~/desa_digital

# Run migrations
python manage.py migrate --settings=config.settings_prod

# Create superuser
python manage.py createsuperuser --settings=config.settings_prod

# Collect static files
python manage.py collectstatic --noinput --settings=config.settings_prod
```

### 5.2 Setup Static & Media Folders

```bash
# Create folders
mkdir -p public_html/static
mkdir -p public_html/media
mkdir -p logs

# Set permissions
chmod 755 public_html/static
chmod 755 public_html/media
chmod 755 logs
```

### 5.3 Populate Data (Opsional)

```bash
# Populate dummy data
python manage.py populate_dummy --settings=config.settings_prod
```

---

## 🔧 Step 6: Configure Apache

### 6.1 Update .htaccess

File `.htaccess` sudah disediakan. Pastikan ada di root project:

```apache
RewriteEngine On
RewriteBase /

# Static files
RewriteCond %{REQUEST_URI} ^/static/ [OR]
RewriteCond %{REQUEST_URI} ^/media/
RewriteRule ^.*$ - [L]

# Django WSGI
RewriteCond %{REQUEST_FILENAME} !-f
RewriteRule ^(.*)$ passenger_wsgi.py/$1 [QSA,L]
```

### 6.2 Restart Application

Di **Setup Python App** cPanel, click **Restart**.

---

## 🌐 Step 7: Domain Configuration

### Via cPanel (Main Domain)

1. Domain otomatis point ke `public_html/`
2. Pastikan project ada di `/home/username/desa_digital`

### Via Subdomain

1. **cPanel → Subdomains**
2. Create subdomain: `desa.yourdomain.com`
3. Document Root: `/home/username/desa_digital`

### Update DNS (Jika Domain Baru)

1. Point A Record ke IP server
2. Wait 24-48 hours untuk propagasi

---

## ✅ Step 8: Testing

### 8.1 Test Frontend

Buka: `http://yourdomain.com/`

Harus menampilkan homepage.

### 8.2 Test Backend

Buka: `http://yourdomain.com/backend/`

Login dengan superuser yang dibuat.

### 8.3 Test Static Files

Check apakah CSS/JS load dengan benar.

### 8.4 Test Media Upload

Upload gambar via backend, pastikan muncul di frontend.

---

## 🔒 Step 9: Security Checklist

- [ ] `DEBUG = False` di `.env`
- [ ] Generate strong `SECRET_KEY`
- [ ] Set proper `ALLOWED_HOSTS`
- [ ] Database password yang kuat
- [ ] File permissions correct (755 untuk folder, 644 untuk files)
- [ ] `.env` tidak ter-upload ke git (ada di `.gitignore`)
- [ ] Setup SSL certificate (HTTPS) via cPanel
- [ ] Enable `SECURE_SSL_REDIRECT` jika pakai HTTPS

---

## 🐛 Troubleshooting

### Error 500 - Internal Server Error

**Check logs:**
```bash
cd ~/desa_digital
cat logs/django_error.log
```

**Common causes:**
- Database credentials salah
- `ALLOWED_HOSTS` belum di-set
- Static files belum di-collect
- Permission issues

### Static Files tidak Muncul

```bash
# Collect static files lagi
python manage.py collectstatic --clear --noinput --settings=config.settings_prod

# Check permissions
chmod -R 755 public_html/static
```

### Database Connection Error

Check `.env`:
```env
DB_HOST=localhost    # Bukan 127.0.0.1
DB_PORT=3306
```

Test connection:
```bash
mysql -h localhost -u username_dbuser -p username_desadigital
```

### mysqlclient Installation Error

```bash
# Install dependencies
sudo yum install python3-devel mysql-devel  # CentOS
sudo apt-get install python3-dev libmysqlclient-dev  # Ubuntu

# Then install
pip install mysqlclient
```

### Passenger Won't Start

Check `passenger_wsgi.py`:
- Path virtualenv benar
- `DJANGO_SETTINGS_MODULE` benar

Restart:
```bash
# Via cPanel Python App
# Atau touch file:
touch passenger_wsgi.py
```

---

## 🔄 Update/Deploy Changes

### Update Code

```bash
# SSH ke server
ssh username@yourdomain.com

# Navigate
cd ~/desa_digital

# Pull changes (jika pakai git)
git pull origin main

# Activate venv
source ~/virtualenv/desa_digital/bin/activate

# Install new dependencies jika ada
pip install -r requirements.txt

# Run migrations jika ada
python manage.py migrate --settings=config.settings_prod

# Collect static files
python manage.py collectstatic --noinput --settings=config.settings_prod

# Restart Passenger
touch passenger_wsgi.py
```

### Via FTP (Tanpa Git)

1. Upload files yang berubah via FTP
2. Restart via cPanel Python App

---

## 📊 Monitoring

### Check Logs

```bash
# Django errors
tail -f ~/desa_digital/logs/django_error.log

# Passenger errors
tail -f ~/logs/desa_digital_error_log
```

### Database Backup

**Via cPanel:**
1. **Backup Wizard**
2. Backup → MySQL Databases

**Via SSH:**
```bash
mysqldump -u username_dbuser -p username_desadigital > backup_$(date +%Y%m%d).sql
```

### Regular Maintenance

```bash
# Clean up sessions
python manage.py clearsessions --settings=config.settings_prod

# Check database integrity
python manage.py check --settings=config.settings_prod
```

---

## 📞 Support

Jika ada masalah:

1. Check logs terlebih dahulu
2. Review checklist di atas
3. Contact hosting support untuk server issues
4. Check Django documentation

---

## 🎯 Checklist Final

- [ ] Database created & configured
- [ ] `.env` file dengan production config
- [ ] Files uploaded & extracted
- [ ] Python app setup di cPanel
- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Migrations run
- [ ] Static files collected
- [ ] Superuser created
- [ ] `.htaccess` configured
- [ ] Application restarted
- [ ] Domain pointing correctly
- [ ] Frontend tested
- [ ] Backend tested
- [ ] SSL certificate installed (recommended)
- [ ] Backup strategy in place

---

**Selamat! Website desa Anda sudah live di production! 🎉**
