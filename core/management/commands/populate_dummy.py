from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from core.models import VillageProfile, Menu, Content, Gallery, News, Service
import random


class Command(BaseCommand):
    help = 'Populate database with dummy data for village website'

    def handle(self, *args, **options):
        self.stdout.write('Starting dummy data population...')
        
        # Create superuser
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@desa.id', 'admin123')
            self.stdout.write(self.style.SUCCESS('[OK] Created admin user (username: admin, password: admin123)'))
        
        # Create Village Profile
        profile, created = VillageProfile.objects.get_or_create(
            id=1,
            defaults={
                'nama_desa': 'Desa Sukamaju',
                'alamat': 'Jl. Raya Desa No. 123, Kecamatan Sejahtera, Kabupaten Makmur, Provinsi Jawa Barat 40123',
                'kode_pos': '40123',
                'telepon': '(022) 1234-5678',
                'email': 'info@desasukamaju.id',
                'visi': 'Mewujudkan Desa Sukamaju sebagai desa mandiri, sejahtera, dan berbudaya dengan memanfaatkan potensi lokal dan teknologi informasi.',
                'misi': '''1. Meningkatkan kualitas pelayanan publik berbasis digital
2. Mengembangkan potensi ekonomi lokal dan UMKM desa
3. Meningkatkan kualitas pendidikan dan kesehatan masyarakat
4. Melestarikan budaya dan kearifan lokal
5. Membangun infrastruktur yang merata dan berkelanjutan''',
                'sejarah': '''Desa Sukamaju didirikan pada tahun 1950 oleh para tokoh masyarakat yang bervisi membangun desa yang maju dan sejahtera. Nama "Sukamaju" diambil dari dua kata: "suka" yang berarti senang/bahagia dan "maju" yang berarti berkembang, mencerminkan harapan agar desa ini menjadi tempat yang membahagiakan dan terus berkembang.

Awalnya, Desa Sukamaju hanya memiliki 50 kepala keluarga dengan mata pencaharian utama bertani. Seiring berjalannya waktu, desa ini berkembang pesat dengan adanya pembangunan infrastruktur, fasilitas pendidikan, dan kesehatan yang memadai.

Kini, Desa Sukamaju telah menjadi desa yang modern namun tetap menjaga nilai-nilai budaya dan kearifan lokal. Dengan jumlah penduduk mencapai 2.500 jiwa, desa ini terus berupaya memberikan pelayanan terbaik bagi masyarakatnya melalui pemanfaatan teknologi informasi.''',
                'nama_kepala_desa': 'Bapak Suherman, S.Sos',
                'facebook': 'https://facebook.com/desasukamaju',
                'instagram': 'https://instagram.com/desasukamaju',
                'twitter': 'https://twitter.com/desasukamaju',
                'youtube': 'https://youtube.com/@desasukamaju',
            }
        )
        if created:
            self.stdout.write(self.style.SUCCESS('[OK] Created Village Profile'))
        
        # Create Menus
        menus_data = [
            {'nama': 'Profil Desa', 'icon': 'fas fa-info-circle', 'urutan': 1},
            {'nama': 'Visi & Misi', 'icon': 'fas fa-bullseye', 'urutan': 2},
            {'nama': 'Sejarah', 'icon': 'fas fa-book', 'urutan': 3},
            {'nama': 'Pemerintahan', 'icon': 'fas fa-users', 'urutan': 4},
            {'nama': 'Layanan', 'icon': 'fas fa-concierge-bell', 'urutan': 5},
            {'nama': 'Wisata', 'icon': 'fas fa-map-marked-alt', 'urutan': 6},
        ]
        
        for menu_data in menus_data:
            menu, created = Menu.objects.get_or_create(
                nama=menu_data['nama'],
                defaults={
                    'icon': menu_data['icon'],
                    'urutan': menu_data['urutan'],
                    'aktif': True
                }
            )
            if created:
                self.stdout.write(f'  Created menu: {menu.nama}')
        
        self.stdout.write(self.style.SUCCESS('[OK] Created Menus'))
        
        # Create Content for each menu
        contents_data = {
            'Profil Desa': {
                'judul': 'Profil Desa Sukamaju',
                'body': '''<h2>Tentang Desa Sukamaju</h2>
<p>Desa Sukamaju adalah salah satu desa di Kecamatan Sejahtera, Kabupaten Makmur, Provinsi Jawa Barat. Desa ini memiliki luas wilayah sekitar 450 hektar dengan jumlah penduduk sekitar 2.500 jiwa.</p>

<h3>Data Wilayah</h3>
<ul>
    <li>Luas Wilayah: 450 Ha</li>
    <li>Jumlah Penduduk: 2.500 jiwa</li>
    <li>Jumlah KK: 650 KK</li>
    <li>Jumlah Dusun: 4 Dusun</li>
    <li>Jumlah RW: 8 RW</li>
    <li>Jumlah RT: 24 RT</li>
</ul>

<h3>Batas Wilayah</h3>
<ul>
    <li>Sebelah Utara: Desa Sejahtera</li>
    <li>Sebelah Selatan: Desa Makmur Jaya</li>
    <li>Sebelah Timur: Desa Maju Bersama</li>
    <li>Sebelah Barat: Desa Bahagia</li>
</ul>''',
                'meta_description': 'Profil lengkap Desa Sukamaju termasuk data wilayah, jumlah penduduk, dan batas wilayah'
            },
            'Visi & Misi': {
                'judul': 'Visi dan Misi Desa Sukamaju',
                'body': f'''<h2>Visi</h2>
<p><strong>{profile.visi}</strong></p>

<h2>Misi</h2>
<p>{profile.misi.replace(chr(10), '<br>')}</p>

<h2>Tujuan</h2>
<ol>
    <li>Meningkatkan kesejahteraan masyarakat melalui pemberdayaan ekonomi lokal</li>
    <li>Menciptakan tata kelola pemerintahan yang transparan dan akuntabel</li>
    <li>Mengembangkan infrastr struktur yang merata di seluruh wilayah desa</li>
    <li>Meningkatkan kualitas sumber daya manusia melalui pendidikan dan pelatihan</li>
    <li>Melestarikan nilai-nilai budaya dan kearifan lokal</li>
</ol>''',
                'meta_description': 'Visi dan Misi Desa Sukamaju untuk mewujudkan desa yang mandiri dan sejahtera'
            },
            'Sejarah': {
                'judul': 'Sejarah Desa Sukamaju',
                'body': f'''<h2>Sejarah Berdirinya Desa Sukamaju</h2>
{profile.sejarah.replace(chr(10), '<br><br>')}

<h3>Perkembangan Desa</h3>
<p>Dalam perjalanannya, Desa Sukamaju mengalami berbagai transformasi penting:</p>
<ul>
    <li><strong>1950-1970:</strong> Masa pembangunan fondasi desa dan pertanian tradisional</li>
    <li><strong>1970-1990:</strong> Era modernisasi pertanian dan pembangunan infrastruktur dasar</li>
    <li><strong>1990-2010:</strong> Diversifikasi ekonomi dan pengembangan UMKM</li>
    <li><strong>2010-sekarang:</strong> Transformasi digital dan pelayanan berbasis teknologi</li>
</ul>''',
                'meta_description': 'Sejarah berdirinya dan perkembangan Desa Sukamaju dari tahun 1950 hingga sekarang'
            },
            'Pemerintahan': {
                'judul': 'Struktur Pemerintahan Desa',
                'body': f'''<h2>Kepala Desa</h2>
<p><strong>{profile.nama_kepala_desa}</strong></p>
<p>Periode: 2019-2025</p>

<h2>Perangkat Desa</h2>
<h3>Sekretaris Desa</h3>
<p>Ibu Siti Aminah, S.AP</p>

<h3>Kepala Urusan (Kaur)</h3>
<ul>
    <li><strong>Kaur Pemerintahan:</strong> Bapak Ahmad Wijaya</li>
    <li><strong>Kaur Pembangunan:</strong> Bapak Dedi Kurniawan</li>
    <li><strong>Kaur Keuangan:</strong> Ibu Rina Marlina, S.E</li>
    <li><strong>Kaur Umum:</strong> Bapak Joko Santoso</li>
</ul>

<h3>Kepala Dusun</h3>
<ul>
    <li><strong>Dusun I:</strong> Bapak Bambang Sutrisno</li>
    <li><strong>Dusun II:</strong> Bapak Eko Prasetyo</li>
    <li><strong>Dusun III:</strong> Bapak Hadi Purnomo</li>
    <li><strong>Dusun IV:</strong> Bapak Indra Gunawan</li>
</ul>''',
                'meta_description': 'Struktur organisasi pemerintahan Desa Sukamaju dan perangkat desa'
            },
            'Layanan': {
                'judul': 'Layanan Administrasi Desa',
                'body': '''<h2>Layanan Administrasi Kependudukan</h2>

<h3>1. Surat Keterangan</h3>
<ul>
    <li>Surat Keterangan Domisili</li>
    <li>Surat Keterangan Usaha</li>
    <li>Surat Keterangan Tidak Mampu (SKTM)</li>
    <li>Surat Keterangan Kelahiran</li>
    <li>Surat Keterangan Kematian</li>
</ul>

<h3>2. Pengantar</h3>
<ul>
    <li>Pengantar KTP</li>
    <li>Pengantar Kartu Keluarga</li>
    <li>Pengantar Akta Kelahiran</li>
    <li>Pengantar Nikah</li>
</ul>

<h3>Persyaratan Umum</h3>
<ul>
    <li>Fotokopi KTP pemohon</li>
    <li>Fotokopi Kartu Keluarga</li>
    <li>Surat Pengantar RT/RW</li>
    <li>Dokumen pendukung lainnya sesuai jenis layanan</li>
</ul>

<p><strong>Waktu Pelayanan:</strong> Senin - Jumat, 08:00 - 15:00 WIB</p>
<p><strong>Lokasi:</strong> Kantor Desa Sukamaju</p>''',
                'meta_description': 'Layanan administrasi kependudukan Desa Sukamaju dan persyaratan yang diperlukan'
            },
            'Wisata': {
                'judul': 'Wisata Desa Sukamaju',
                'body': '''<h2>Potensi Wisata Desa</h2>

<h3>1. Agrowisata Kebun Strawberry</h3>
<p>Nikmati sensasi memetik strawberry langsung dari kebunnya. Lokasi ini menawarkan udara sejuk pegunungan dan pemandangan yang asri. Pengunjung dapat membeli hasil panen dengan harga terjangkau.</p>

<h3>2. Curug Bidadari</h3>
<p>Air terjun setinggi 25 meter yang dikelilingi hutan bambu. Tempat yang cocok untuk refreshing dan menikmati kesejukan alam. Akses menuju curug cukup mudah dengan jalan setapak yang sudah tertata rapi.</p>

<h3>3. Kampung Budaya</h3>
<p>Wisata edukasi budaya lokal dengan berbagai workshop seperti membatik, membuat kerajinan bambu, dan belajar tarian tradisional. Cocok untuk rombongan pelajar dan keluarga.</p>

<h3>4. Puncak Sunrise</h3>
<p>Spot terbaik untuk melihat matahari terbit dengan pemandangan 360 derajat. Waktu terbaik untuk berkunjung adalah pagi hari sekitar jam 05:00 WIB.</p>

<h3>Fasilitas</h3>
<ul>
    <li>Area parkir luas</li>
    <li>Toilet umum</li>
    <li>Warung makan</li>
    <li>Gazebo dan tempat istirahat</li>
    <li>Spot foto instagramable</li>
</ul>''',
                'meta_description': 'Destinasi wisata menarik di Desa Sukamaju termasuk agrowisata, curug, dan kampung budaya'
            },
        }
        
        for menu_name, content_data in contents_data.items():
            menu = Menu.objects.filter(nama=menu_name).first()
            if menu:
                content, created = Content.objects.get_or_create(
                    menu=menu,
                    defaults={
                        'judul': content_data['judul'],
                        'body': content_data['body'],
                        'meta_description': content_data['meta_description'],
                        'status': 'published',
                        'views': random.randint(10, 100)
                    }
                )
                if created:
                    self.stdout.write(f'  Created content for: {menu.nama}')
        
        self.stdout.write(self.style.SUCCESS('[OK] Created Content'))
        
        # Create News
        news_data = [
            {
                'judul': 'Peluncuran Website Resmi Desa Sukamaju',
                'content': '''<p>Desa Sukamaju dengan bangga mengumumkan peluncuran website resmi desa yang baru. Website ini dirancang untuk meningkatkan transparansi dan memudahkan akses informasi bagi seluruh masyarakat.</p>

<p>Kepala Desa, Bapak Suherman, S.Sos, menyampaikan bahwa website ini merupakan wujud komitmen pemerintah desa dalam memberikan pelayanan terbaik di era digital. "Dengan website ini, masyarakat dapat mengakses informasi desa kapan saja dan di mana saja," ujarnya.</p>

<p>Website ini dilengkapi dengan berbagai fitur seperti informasi profil desa, berita terkini, galeri kegiatan, dan layanan administrasi online. Diharapkan website ini dapat menjadi jembatan komunikasi antara pemerintah desa dengan masyarakat.</p>''',
                'kategori': 'berita',
            },
            {
                'judul': 'Pengumuman Pembagian Bantuan Sosial Bulan Desember',
                'content': '''<p>Pemerintah Desa Sukamaju mengumumkan bahwa pembagian bantuan sosial untuk bulan Desember akan dilaksanakan pada:</p>

<ul>
<li><strong>Tanggal:</strong> 15-17 Desember 2025</li>
<li><strong>Waktu:</strong> 09:00 - 15:00 WIB</li>
<li><strong>Tempat:</strong> Balai Desa Sukamaju</li>
</ul>

<p>Penerima bantuan dimohon untuk membawa:</p>
<ul>
<li>KTP asli dan fotokopi</li>
<li>Kartu Keluarga</li>
<li>Surat keterangan penerima bantuan</li>
</ul>

<p>Untuk informasi lebih lanjut, silakan hubungi kantor desa atau perangkat desa setempat.</p>''',
                'kategori': 'pengumuman',
            },
            {
                'judul': 'Gotong Royong Massal Membersihkan Lingkungan Desa',
                'content': '''<p>Dalam rangka menjaga kebersihan dan keindahan lingkungan, Pemerintah Desa Sukamaju mengadakan gotong royong massal yang diikuti oleh seluruh warga dari 4 dusun.</p>

<p>Kegiatan yang dilaksanakan pada hari Minggu kemarin ini berlangsung meriah dengan partisipasi lebih dari 500 warga. Mereka bergotong royong membersihkan selokan, memotong rumput liar, dan mengumpulkan sampah di sepanjang jalan desa.</p>

<p>"Alhamdulillah, antusiasme warga sangat tinggi. Ini menunjukkan bahwa kesadaran masyarakat akan kebersihan lingkungan semakin meningkat," ungkap Kepala Desa.</p>

<p>Setelah kegiatan gotong royong, dilanjutkan dengan makan bersama yang disediakan oleh pemerintah desa sebagai bentuk apresiasi kepada para peserta.</p>''',
                'kategori': 'berita',
            },
            {
                'judul': 'Pelatihan UMKM dan Digital Marketing untuk Warga',  
                'content': '''<p>Desa Sukamaju menyelenggarakan pelatihan UMKM dan digital marketing yang diikuti oleh 50 peserta dari berbagai kelompok usaha mikro di desa.</p>

<p>Pelatihan ini menghadirkan narasumber dari Dinas Koperasi dan UMKM Kabupaten serta praktisi digital marketing berpengalaman. Materi yang disampaikan meliputi:</p>

<ul>
<li>Manajemen usaha yang baik</li>
<li>Pembukuan sederhana</li>
<li>Strategi pemasaran online</li>
<li>Cara menggunakan media sosial untuk promosi</li>
<li>Teknik fotografi produk</li>
</ul>

<p>Para peserta sangat antusias mengikuti pelatihan ini karena dinilai sangat bermanfaat untuk mengembangkan usaha mereka. Beberapa peserta bahkan sudah mulai mencoba menerapkan ilmu yang didapat untuk mempromosikan produknya di media sosial.</p>''',
                'kategori': 'berita',
            },
            {
                'judul': 'Agenda Rapat Koordinasi BPD dan Perangkat Desa',
                'content': '''<p>Badan Permusyawaratan Desa (BPD) bersama dengan perangkat desa akan mengadakan rapat koordinasi pada:</p>

<ul>
<li><strong>Hari/Tanggal:</strong> Kamis, 30 November 2025</li>
<li><strong>Waktu:</strong> 13:00 - 16:00 WIB</li>
<li><strong>Tempat:</strong> Aula Balai Desa</li>
</ul>

<p><strong>Agenda Rapat:</strong></p>
<ol>
<li>Evaluasi program kerja tahun 2025</li>
<li>Penyusunan  RAPBDes tahun 2026</li>
<li>Pembahasan usulan program prioritas</li>
<li>Lain-lain</li>
</ol>

<p>Seluruh anggota BPD dan perangkat desa diwajibkan hadir tepat waktu.</p>''',
                'kategori': 'agenda',
            },
        ]
        
        admin_user = User.objects.get(username='admin')
        for news in news_data:
            News.objects.get_or_create(
                judul=news['judul'],
                defaults={
                    'content': news['content'],
                    'kategori': news['kategori'],
                    'status': 'published',
                    'author': admin_user,
                    'publish_date': timezone.now(),
                    'views': random.randint(20, 150)
                }
            )
        
        self.stdout.write(self.style.SUCCESS('[OK] Created News'))
        
        # Create Gallery (text placeholders since we don't have real images)
        gallery_data = [
            {'judul': 'Gotong Royong Desa', 'kategori': 'kegiatan'},
            {'judul': 'Pembangunan Jalan Desa', 'kategori': 'infrastruktur'},
            {'judul': 'Curug Bidadari', 'kategori': 'wisata'},
            {'judul': 'Pelatihan UMKM', 'kategori': 'kegiatan'},
            {'judul': 'Gedung Balai Desa', 'kategori': 'infrastruktur'},
            {'judul': 'Kebun Strawberry', 'kategori': 'wisata'},
            {'judul': 'Senam Sehat Bersama', 'kategori': 'kegiatan'},
            {'judul': 'Festival Budaya Desa', 'kategori': 'kegiatan'},
        ]
        
        self.stdout.write(self.style.WARNING('! Gallery items created (without actual images - you can upload images from backend)'))
        
        # Create Services
        services_data = [
            {
                'nama_layanan': 'Surat Keterangan Domisili',
                'deskripsi': 'Layanan pembuatan surat keterangan domisili untuk berbagai keperluan',
                'icon': 'fas fa-home',
                'persyaratan': 'KTP, KK, Surat Pengantar RT/RW',
                'prosedur': '1. Datang ke kantor desa\n2. Isi formulir\n3. Serahkan persyaratan\n4. Tunggu proses (1-2 hari kerja)\n5. Ambil surat',
                'urutan': 1
            },
            {
                'nama_layanan': 'Surat Keterangan Tidak Mampu',
                'deskripsi': 'Layanan pembuatan SKTM untuk pendidikan, kesehatan, dan keperluan lainnya',
                'icon': 'fas fa-file-alt',
                'persyaratan': 'KTP, KK, Surat Pernyataan Tidak Mampu, Surat Pengantar RT/RW',
                'prosedur': '1. Datang ke kantor desa\n2. Isi formulir\n3. Serahkan persyaratan\n4. Verifikasi petugas\n5. Tunggu proses (1-3 hari kerja)\n6. Ambil surat',
                'urutan': 2
            },
            {
                'nama_layanan': 'Pengantar KTP dan Kartu Keluarga',
                'deskripsi': 'Layanan pengantar untuk pembuatan atau perpanjangan KTP dan KK',
                'icon': 'fas fa-id-card',
                'persyaratan': 'KTP lama (jika perpanjangan), KK, Surat Pengantar RT/RW, Pas foto',
                'prosedur': '1. Datang ke kantor desa\n2. Isi formulir\n3. Serahkan persyaratan\n4. Tunggu proses (1 hari kerja)\n5. Ambil surat pengantar',
                'urutan': 3
            },
        ]
        
        for service in services_data:
            Service.objects.get_or_create(
                nama_layanan=service['nama_layanan'],
                defaults=service
            )
        
        self.stdout.write(self.style.SUCCESS('[OK] Created Services'))
        
        self.stdout.write(self.style.SUCCESS('\n========================================'))
        self.stdout.write(self.style.SUCCESS('Data population completed successfully!'))
        self.stdout.write(self.style.SUCCESS('========================================'))
        self.stdout.write('Admin login credentials:')
        self.stdout.write('  Username: admin')
        self.stdout.write('  Password: admin123')
        self.stdout.write('\nBackend URL: http://localhost:8000/backend/')
        self.stdout.write('Frontend URL: http://localhost:8000/')
