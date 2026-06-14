from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt


OUTPUT = "Laporan_Remedial_Asessment2_SmartWaste_Monitor.docx"
ASSET_DIR = Path("laporan_assets")


def set_normal(doc):
    style = doc.styles["Normal"]
    style.font.name = "Times New Roman"
    style.font.size = Pt(12)
    style.paragraph_format.space_after = Pt(6)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)


def add_title(doc, text, size=16):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    return p


def add_heading(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(14)
    return p


def add_subheading(doc, text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = True
    return p


def add_para(doc, text=""):
    return doc.add_paragraph(text)


def add_number(doc, text):
    return doc.add_paragraph(text, style="List Number")


def add_bullet(doc, text):
    return doc.add_paragraph(text, style="List Bullet")


def add_image(doc, filename, width=6.2):
    path = ASSET_DIR / filename
    if not path.exists():
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(path), width=Inches(width))


def cover(doc):
    for _ in range(4):
        add_para(doc)
    add_title(doc, "LAPORAN Remedial", 18)
    add_title(doc, "ASESMEN 2", 18)
    for _ in range(3):
        add_para(doc)
    add_para(doc, "Nama : ........................................................")
    add_para(doc, "NIM : ........................................................")
    add_para(doc, "Kelas : ........................................................")
    add_para(doc, "Mata Kuliah : Pemrograman Web")
    doc.add_page_break()


def build():
    doc = Document()
    set_normal(doc)
    cover(doc)

    add_heading(doc, "Tujuan Praktikum")
    tujuan = [
        "Mahasiswa mampu mengimplementasikan arsitektur Model-View-Controller (MVC) menggunakan framework CodeIgniter 3 (HMVC).",
        "Mahasiswa mampu merancang dan membuat RESTful API untuk operasi CRUD (Create, Read, Update, Delete) data monitoring sampah kota menggunakan format data JSON dan HTTP Method (GET, POST, PUT, DELETE).",
        "Mahasiswa mampu mengimplementasikan keamanan autentikasi API menggunakan JSON Web Token (JWT).",
        "Mahasiswa mampu menghubungkan dan mengintegrasikan frontend berbasis Single Page Application (SPA) React JS dengan backend RESTful API.",
        "Mahasiswa memahami logika otomatisasi klasifikasi status kondisi sampah menggunakan PHP conditional logic.",
    ]
    for item in tujuan:
        add_number(doc, item)

    add_heading(doc, "Alat dan Bahan")
    add_para(doc, "Perangkat Keras: Laptop / Komputer PC.")
    add_para(doc, "Perangkat Lunak:")
    alat = [
        "OS: Windows.",
        "Web Server Stack: XAMPP (Apache Web Server & MariaDB/MySQL Database).",
        "Database Management Tool: phpMyAdmin.",
        "Backend Framework: PHP (CodeIgniter 3 + HMVC extension).",
        "Frontend Library: React JS.",
        "Text Editor: Visual Studio Code.",
        "API Client Tool: Postman (untuk uji coba endpoint API).",
    ]
    for item in alat:
        add_bullet(doc, item)

    add_heading(doc, "Langkah Langkah")
    add_subheading(doc, "Langkah 1: Setup Proyek dan Database")
    langkah_1 = [
        "Buat folder proyek dengan nama smartwaste_monitor di direktori htdocs/.",
        "Buka phpMyAdmin dan buat database baru bernama smartwaste_monitor.",
        "Import berkas struktur tabel dari berkas database_smartwaste_monitor.sql yang memiliki struktur: Tabel users untuk menyimpan data operator (id, nama, email, password) dan tabel monitoring untuk menyimpan data monitoring sampah (id, user_id, lokasi_tempat_sampah, waktu_monitoring, volume_sampah, status_kondisi, deskripsi, foto_bukti).",
        "Konfigurasikan koneksi database di berkas application/config/database.php.",
    ]
    for item in langkah_1:
        add_number(doc, item)

    add_subheading(doc, "Langkah 2: Pembuatan Backend MVC (PHP Klasik)")
    langkah_2 = [
        "Buat modul bernama Traffic di direktori application/modules/Traffic.",
        "Buat berkas model Monitoring_model.php untuk melayani pengambilan data (SELECT, INSERT, UPDATE, DELETE) dengan database.",
        "Buat controller Auth.php untuk menangani fitur Registrasi, Login, dan Logout berbasis Session PHP.",
        "Buat controller Monitoring.php untuk menangani operasi CRUD monitoring sampah, upload file bukti fisik ke direktori uploads/, serta logika penentuan status otomatis.",
        "Buat berkas tampilan (Views) di folder views/ untuk layout form login, daftar monitoring, dashboard statistik, dan form tambah/edit data.",
        "Konfigurasikan rute di berkas application/config/routes.php agar dapat diakses melalui link localhost/smartwaste_monitor/.",
    ]
    for item in langkah_2:
        add_number(doc, item)

    add_subheading(doc, "Langkah 3: Pembuatan RESTful API (Backend API)")
    langkah_3 = [
        "Buat modul bernama Api di direktori application/modules/Api.",
        "Buat controller Auth.php di dalam modul Api untuk menangani otentikasi JWT (registrasi, login, dan profile checking /api/auth/me).",
        "Buat controller Monitoring.php di dalam modul Api untuk memproses request RESTful API monitoring sampah dengan format JSON.",
        "Konfigurasikan endpoint rute API pada routes.php sesuai dengan spesifikasi soal: GET /api/monitoring, GET /api/monitoring/{id}, POST /api/monitoring, PUT /api/monitoring/{id}, DELETE /api/monitoring/{id}.",
        "API dapat diuji menggunakan Postman dengan token JWT dari endpoint login.",
    ]
    for item in langkah_3:
        add_number(doc, item)

    add_subheading(doc, "Langkah 4: Pembuatan Frontend React JS")
    langkah_4 = [
        "Buat halaman React pada route /react.",
        "Buat halaman Login dan Register yang menembak ke endpoint API autentikasi menggunakan Fetch API dan menyimpan token JWT di localStorage.",
        "Buat halaman Dashboard untuk menampilkan ringkasan data statistik kondisi sampah (Kosong, Penuh, Overflow) milik operator yang login.",
        "Buat tampilan daftar monitoring dan form tambah data untuk integrasi CRUD dengan API backend.",
        "Hubungkan fitur edit dan hapus data monitoring dengan endpoint PUT dan DELETE.",
        "Pastikan frontend React dapat mengambil data dari RESTful API yang sama.",
    ]
    for item in langkah_4:
        add_number(doc, item)

    add_heading(doc, "5. Hasil dan Dokumentasi Program")
    add_para(doc, "(Silakan ambil screenshot dari browser Anda dan tempatkan pada bagian ini)")
    add_para(doc, "1. Halaman Login & Register (Web Klasik & React)")
    add_image(doc, "01_login.png")
    add_image(doc, "02_register.png")
    add_image(doc, "06_react_login.png")
    add_para(doc, "2. Dashboard Statistik (Web Klasik & React):")
    add_image(doc, "03_dashboard.png")
    add_image(doc, "07_react_dashboard.png", width=6.0)
    add_para(doc, "3. Tabel CRUD Monitoring Sampah & Upload Foto Bukti:")
    add_image(doc, "04_monitoring_list.png")
    add_image(doc, "05_form_tambah.png")
    add_para(doc, "4. Pengujian RESTful API melalui Postman:")
    add_image(doc, "11_api_response.png")

    add_heading(doc, "Dokumentasi")
    add_para(doc, "1. Backend Routing (Soal 0.7 & 1.5)")
    add_image(doc, "08_routing.png")
    add_para(doc, "2. Logika Utama CRUD & Penentuan Status Otomatis (Soal 3 & 5)")
    add_image(doc, "09_status_logic.png")
    add_para(doc, "3. Model Query Database & Filter User Login (Soal 3.6 & Soal 6)")
    add_image(doc, "10_model_query.png")
    add_para(doc, "4. RESTful API Controller (Soal 7)")
    add_image(doc, "11_api_response.png")
    add_para(doc, "5. Integrasi React JS & Fetch API (Soal 9)")
    add_image(doc, "12_react_fetch.png")

    add_heading(doc, "6. Analisis dan Pembahasan")
    add_subheading(doc, "A. Konsep MVC (Model-View-Controller)")
    add_para(doc, "Arsitektur MVC yang diterapkan pada CodeIgniter 3 memisahkan kode program menjadi tiga bagian terpisah:")
    add_bullet(doc, "Model (Monitoring_model.php): Berfungsi mengurus seluruh operasi kueri database (Active Record / Query Builder).")
    add_bullet(doc, "View (list.php, form.php): Mengurus tampilan HTML dan CSS ke mata pengguna.")
    add_bullet(doc, "Controller (Monitoring.php): Menjadi jembatan pengolah logika bisnis, mengambil input user, memproses file upload, dan mengarahkan data ke Model/View.")

    add_subheading(doc, "B. Otomatisasi Status Kondisi Sampah (PHP Logic)")
    add_para(doc, "Sesuai dengan ketentuan soal, klasifikasi kondisi sampah ditentukan menggunakan logic conditional statement if-elseif berdasarkan volume sampah pada input.")
    add_para(doc, "Logika ini menjamin klasifikasi yang presisi: volume 0-40% dikategorikan Kosong, volume 41-80% dikategorikan Penuh, dan volume lebih dari 80% dikategorikan Overflow.")

    add_subheading(doc, "C. RESTful API & Keamanan JWT")
    add_para(doc, "API yang dirancang menggunakan format respons JSON dan mematuhi aturan HTTP Methods. Keamanan dijamin menggunakan JWT:")
    add_bullet(doc, "Setelah login berhasil, backend menghasilkan payload token terenkripsi yang dikirim ke React.")
    add_bullet(doc, "Setiap kali React melakukan fetch data ke backend API, React menyematkan token tersebut pada header HTTP: Authorization: Bearer <token_jwt>.")
    add_bullet(doc, "Backend memverifikasi token sebelum memberikan akses database.")

    add_subheading(doc, "D. Single Page Application (SPA) React JS")
    add_para(doc, "Frontend React JS terintegrasi secara asinkronus (asynchronous) menggunakan Fetch API. Aplikasi memuat data secara dinamis tanpa perlu melakukan memuat ulang halaman (page reload), sehingga memberikan pengalaman pengguna yang cepat dan responsif.")

    add_heading(doc, "7. Kesimpulan")
    kesimpulan = [
        "Pemisahan struktur program menggunakan arsitektur MVC memudahkan proses perawatan kode (code maintenance) dan pengembangan jangka panjang.",
        "Pembuatan RESTful API dengan otentikasi JWT memungkinkan integrasi sistem yang aman dengan berbagai jenis platform frontend secara fleksibel.",
        "Integrasi React JS dan RESTful API backend berhasil menciptakan aplikasi web modern (SPA) yang responsif, cepat, dan memiliki nilai estetika antarmuka yang tinggi.",
    ]
    for item in kesimpulan:
        add_number(doc, item)

    add_heading(doc, "8. Lampiran")
    add_para(doc, "Link repositori GitHub:")
    add_para(doc, "........................................................")
    doc.save(OUTPUT)


if __name__ == "__main__":
    build()
