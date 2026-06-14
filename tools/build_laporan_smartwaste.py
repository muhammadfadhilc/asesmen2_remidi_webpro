from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = "Laporan_Remedial_SmartWaste_Monitor.docx"


def set_cell_shading(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=80, start=120, bottom=80, end=120):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for m, v in [("top", top), ("start", start), ("bottom", bottom), ("end", end)]:
        node = tc_mar.find(qn(f"w:{m}"))
        if node is None:
            node = OxmlElement(f"w:{m}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(v))
        node.set(qn("w:type"), "dxa")


def set_table_geometry(table, widths):
    table.alignment = WD_TABLE_ALIGNMENT.LEFT
    table.autofit = False

    tbl = table._tbl
    tbl_pr = tbl.tblPr
    tbl_w = tbl_pr.find(qn("w:tblW"))
    if tbl_w is None:
        tbl_w = OxmlElement("w:tblW")
        tbl_pr.append(tbl_w)
    tbl_w.set(qn("w:w"), str(sum(widths)))
    tbl_w.set(qn("w:type"), "dxa")

    tbl_ind = tbl_pr.find(qn("w:tblInd"))
    if tbl_ind is None:
        tbl_ind = OxmlElement("w:tblInd")
        tbl_pr.append(tbl_ind)
    tbl_ind.set(qn("w:w"), "120")
    tbl_ind.set(qn("w:type"), "dxa")

    tbl_grid = tbl.tblGrid
    for child in list(tbl_grid):
        tbl_grid.remove(child)
    for width in widths:
        grid_col = OxmlElement("w:gridCol")
        grid_col.set(qn("w:w"), str(width))
        tbl_grid.append(grid_col)

    for row in table.rows:
        for idx, cell in enumerate(row.cells):
            cell.width = Pt(widths[idx] / 20)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(widths[idx]))
            tc_w.set(qn("w:type"), "dxa")
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER


def add_page_number(section):
    footer = section.footer
    paragraph = footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("Halaman ")
    run.font.size = Pt(9)
    fld_char_1 = OxmlElement("w:fldChar")
    fld_char_1.set(qn("w:fldCharType"), "begin")
    instr_text = OxmlElement("w:instrText")
    instr_text.set(qn("xml:space"), "preserve")
    instr_text.text = "PAGE"
    fld_char_2 = OxmlElement("w:fldChar")
    fld_char_2.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char_1)
    run._r.append(instr_text)
    run._r.append(fld_char_2)


def add_heading(doc, text, level=1):
    paragraph = doc.add_heading(text, level=level)
    return paragraph


def add_body(doc, text):
    paragraph = doc.add_paragraph(text)
    paragraph.style = doc.styles["Normal"]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return paragraph


def add_bullet(doc, text):
    paragraph = doc.add_paragraph(text, style="List Bullet")
    paragraph.paragraph_format.space_after = Pt(4)
    paragraph.paragraph_format.line_spacing = 1.167
    return paragraph


def add_number(doc, text):
    paragraph = doc.add_paragraph(text, style="List Number")
    paragraph.paragraph_format.space_after = Pt(4)
    paragraph.paragraph_format.line_spacing = 1.167
    return paragraph


def add_table(doc, headers, rows, widths):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    header_cells = table.rows[0].cells
    for idx, header in enumerate(headers):
        paragraph = header_cells[idx].paragraphs[0]
        paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = paragraph.add_run(header)
        run.bold = True
        run.font.size = Pt(10)
        set_cell_shading(header_cells[idx], "F2F4F7")
    for row_data in rows:
        cells = table.add_row().cells
        for idx, value in enumerate(row_data):
            paragraph = cells[idx].paragraphs[0]
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(value)
            run.font.size = Pt(10)
    set_table_geometry(table, widths)
    doc.add_paragraph()
    return table


def configure_styles(doc):
    section = doc.sections[0]
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)
    section.header_distance = Inches(0.492)
    section.footer_distance = Inches(0.492)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_before = Pt(0)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.10

    for style_name, size, color, before, after in [
        ("Heading 1", 16, "2E74B5", 16, 8),
        ("Heading 2", 13, "2E74B5", 12, 6),
        ("Heading 3", 12, "1F4D78", 8, 4),
    ]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)

    for style_name in ["List Bullet", "List Number"]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(11)
        style.paragraph_format.left_indent = Inches(0.5)
        style.paragraph_format.first_line_indent = Inches(-0.25)
        style.paragraph_format.space_after = Pt(8)
        style.paragraph_format.line_spacing = 1.167


def build():
    doc = Document()
    configure_styles(doc)

    section = doc.sections[0]
    header = section.header.paragraphs[0]
    header.text = "Laporan Remedial - SmartWaste Monitor"
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in header.runs:
        run.font.size = Pt(9)
        run.font.color.rgb = RGBColor(85, 85, 85)
    add_page_number(section)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_after = Pt(12)
    run = title.add_run("LAPORAN HASIL PENGERJAAN PROGRAM")
    run.bold = True
    run.font.size = Pt(16)
    run.font.color.rgb = RGBColor.from_string("0B2545")

    subtitle = doc.add_paragraph()
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle.paragraph_format.space_after = Pt(24)
    run = subtitle.add_run("SmartWaste Monitor - Sistem Monitoring Kondisi Tempat Sampah")
    run.bold = True
    run.font.size = Pt(13)

    add_table(
        doc,
        ["Keterangan", "Isi"],
        [
            ["Nama Mahasiswa", "........................................................"],
            ["NIM", "........................................................"],
            ["Kelas", "........................................................"],
            ["Mata Kuliah", "........................................................"],
            ["Dosen Pengampu", "........................................................"],
            ["Tanggal", "14 Juni 2026"],
        ],
        [2700, 6660],
    )

    add_heading(doc, "1. Pendahuluan", 1)
    add_body(
        doc,
        "Laporan ini disusun sebagai bagian dari kegiatan remedial untuk melanjutkan dan menyelesaikan program asesmen sebelumnya. Program yang dikembangkan adalah SmartWaste Monitor, yaitu aplikasi berbasis web untuk mencatat, mengelola, dan memantau kondisi tempat sampah atau TPS berdasarkan volume sampah yang terisi."
    )
    add_body(
        doc,
        "Aplikasi ini dibuat menggunakan framework CodeIgniter 3 dengan konsep HMVC. Sistem menyediakan fitur autentikasi pengguna, pengelolaan data monitoring, upload foto bukti, klasifikasi otomatis status kondisi sampah, dashboard statistik, serta endpoint API untuk pengujian melalui Postman."
    )

    add_heading(doc, "2. Tujuan Praktikum", 1)
    for item in [
        "Menyelesaikan program asesmen sebelumnya agar fungsi utama aplikasi dapat berjalan dengan baik.",
        "Menyesuaikan seluruh modul dari konsep SmartTraffic menjadi SmartWaste Monitor.",
        "Membuat fitur CRUD data monitoring sampah yang terhubung dengan database MySQL.",
        "Menerapkan upload foto bukti kondisi TPS dengan validasi tipe dan ukuran file.",
        "Menyediakan API berbasis JSON yang dapat diuji menggunakan Postman.",
        "Membuat frontend React JS yang terhubung dengan RESTful API menggunakan fetch API.",
        "Menyusun file database MySQL agar aplikasi dapat di-import dan dijalankan melalui phpMyAdmin.",
    ]:
        add_bullet(doc, item)

    add_heading(doc, "3. Alat dan Bahan", 1)
    for item in [
        "Laptop atau komputer dengan sistem operasi Windows.",
        "XAMPP sebagai web server lokal yang menyediakan Apache, PHP, dan MySQL.",
        "Framework CodeIgniter 3 dengan struktur MVC/HMVC.",
        "Browser web untuk menjalankan aplikasi.",
        "phpMyAdmin untuk import database MySQL.",
        "Postman untuk menguji RESTful API.",
        "React JS melalui CDN untuk frontend yang terhubung ke API.",
    ]:
        add_bullet(doc, item)

    add_heading(doc, "4. Analisis Kebutuhan Sistem", 1)
    add_heading(doc, "4.1 Kebutuhan Fungsional", 2)
    for item in [
        "Pengguna dapat melakukan registrasi dan login.",
        "Pengguna yang belum login tidak dapat mengakses dashboard dan halaman monitoring.",
        "Pengguna dapat menambah, melihat, mengedit, dan menghapus data monitoring sampah.",
        "Setiap data monitoring hanya dapat diakses oleh pengguna pemilik data.",
        "Sistem menghitung status kondisi sampah secara otomatis berdasarkan volume terisi.",
        "Sistem menampilkan ringkasan jumlah data berdasarkan status Kosong, Penuh, dan Overflow.",
        "Sistem menyediakan endpoint API untuk autentikasi dan pengelolaan monitoring.",
        "Sistem menyediakan halaman frontend React untuk login API, menampilkan data dari API, menambah data, mengedit data, menghapus data, dan melihat statistik.",
    ]:
        add_bullet(doc, item)

    add_heading(doc, "4.2 Kebutuhan Nonfungsional", 2)
    for item in [
        "Aplikasi berjalan di lingkungan XAMPP dengan Apache, PHP, dan MySQL.",
        "Database menggunakan MySQL dengan nama smartwaste_monitor.",
        "Framework yang digunakan adalah CodeIgniter 3 dengan struktur modul HMVC.",
        "File foto yang diperbolehkan adalah JPG, JPEG, dan PNG dengan ukuran maksimal 2 MB.",
    ]:
        add_bullet(doc, item)

    add_heading(doc, "5. Perancangan Database", 1)
    add_body(
        doc,
        "Database aplikasi dibuat dalam file database_smartwaste_monitor.sql. Database terdiri dari tabel users untuk data akun dan tabel monitoring untuk data laporan kondisi tempat sampah."
    )
    add_table(
        doc,
        ["Tabel", "Fungsi"],
        [
            ["users", "Menyimpan akun pengguna yang digunakan untuk login dan kepemilikan data monitoring."],
            ["monitoring", "Menyimpan data lokasi TPS, waktu monitoring, volume sampah, status kondisi, deskripsi, dan foto bukti."],
        ],
        [2200, 7160],
    )
    add_table(
        doc,
        ["Kolom Monitoring", "Tipe Data", "Keterangan"],
        [
            ["id", "int", "Primary key data monitoring."],
            ["user_id", "int", "Relasi ke tabel users."],
            ["lokasi_tempat_sampah", "varchar(150)", "Lokasi tempat sampah atau TPS yang dipantau."],
            ["waktu_monitoring", "datetime", "Waktu pengamatan kondisi sampah."],
            ["volume_sampah", "int", "Persentase volume sampah terisi."],
            ["status_kondisi", "enum", "Status otomatis: Kosong, Penuh, atau Overflow."],
            ["deskripsi", "text", "Catatan tambahan kondisi lapangan."],
            ["foto_bukti", "varchar(255)", "Nama file foto bukti yang tersimpan di folder uploads."],
        ],
        [2300, 1800, 5260],
    )

    add_heading(doc, "6. Langkah-Langkah Praktikum dan Implementasi Program", 1)
    add_heading(doc, "6.1 Modul Web", 2)
    add_body(
        doc,
        "Modul web berada pada folder application/modules/Traffic. Modul ini menangani halaman login, register, dashboard, form monitoring, daftar monitoring, proses tambah data, edit data, hapus data, upload foto, dan perhitungan statistik."
    )
    add_heading(doc, "6.2 Modul API", 2)
    add_body(
        doc,
        "Modul API berada pada folder application/modules/Api. Modul ini menyediakan endpoint autentikasi dan monitoring yang dapat diakses melalui Postman. Endpoint yang membutuhkan autentikasi menggunakan header Authorization dengan format Bearer token."
    )
    add_heading(doc, "6.3 Frontend React JS", 2)
    add_body(
        doc,
        "Frontend React JS dibuat pada halaman /react. Halaman ini menggunakan fetch API untuk login, registrasi, mengambil data monitoring dari RESTful API, menambah data dengan FormData dan upload foto, mengedit data menggunakan PUT, menghapus data menggunakan DELETE, serta menampilkan statistik dari endpoint /api/monitoring/stats."
    )
    add_heading(doc, "6.4 Logika Klasifikasi Status", 2)
    add_body(
        doc,
        "Status kondisi sampah dihitung otomatis dari input volume_sampah. Aturan klasifikasi yang digunakan adalah sebagai berikut:"
    )
    add_table(
        doc,
        ["Rentang Volume", "Status", "Keterangan"],
        [
            ["0 sampai 40 persen", "Kosong", "Kapasitas masih aman."],
            ["41 sampai 80 persen", "Penuh", "Kapasitas sudah perlu perhatian."],
            ["81 sampai 100 persen", "Overflow", "Kondisi meluap dan perlu segera ditangani."],
        ],
        [2600, 2000, 4760],
    )

    add_heading(doc, "7. Daftar Endpoint API", 1)
    add_body(doc, "Base URL yang digunakan untuk pengujian Postman adalah http://localhost/smartwaste_monitor/api.")
    add_table(
        doc,
        ["Method", "Endpoint", "Fungsi"],
        [
            ["POST", "/auth/register", "Registrasi akun pengguna."],
            ["POST", "/auth/login", "Login dan mendapatkan token JWT."],
            ["GET", "/auth/me", "Melihat data pengguna yang sedang login."],
            ["GET", "/monitoring", "Menampilkan seluruh data monitoring milik pengguna."],
            ["POST", "/monitoring", "Menambahkan data monitoring baru."],
            ["GET", "/monitoring/{id}", "Melihat detail data monitoring."],
            ["PUT", "/monitoring/{id}", "Memperbarui data monitoring."],
            ["DELETE", "/monitoring/{id}", "Menghapus data monitoring."],
            ["GET", "/monitoring/stats", "Menampilkan statistik monitoring."],
        ],
        [1400, 2900, 5060],
    )

    add_heading(doc, "8. Hasil dan Dokumentasi Program", 1)
    add_body(
        doc,
        "Pengujian dilakukan dengan memeriksa sintaks file PHP, membuka aplikasi melalui browser lokal, menyiapkan endpoint untuk pengujian Postman, dan menambahkan halaman React yang mengambil data dari API. Aplikasi diarahkan ke database smartwaste_monitor sesuai ketentuan Soal D."
    )
    add_table(
        doc,
        ["No", "Skenario Pengujian", "Hasil yang Diharapkan", "Status"],
        [
            ["1", "Registrasi pengguna", "Akun tersimpan pada tabel users.", "Siap diuji"],
            ["2", "Login pengguna", "Sistem mengarahkan ke dashboard dan menyimpan session.", "Siap diuji"],
            ["3", "Tambah monitoring dengan foto", "Data tersimpan dan foto masuk ke folder uploads.", "Siap diuji"],
            ["4", "Klasifikasi volume 85 persen", "Status otomatis menjadi Overflow.", "Siap diuji"],
            ["5", "Edit data monitoring", "Data berubah sesuai input terbaru.", "Siap diuji"],
            ["6", "Hapus data monitoring", "Data dan file foto lama dihapus.", "Siap diuji"],
            ["7", "GET API monitoring", "API mengembalikan data JSON milik user login.", "Siap diuji"],
            ["8", "Frontend React", "Data monitoring dan statistik tampil dari RESTful API menggunakan fetch.", "Siap diuji"],
        ],
        [700, 3100, 4200, 1360],
    )

    add_heading(doc, "9. Cara Menjalankan Program", 1)
    for item in [
        "Jalankan Apache dan MySQL melalui XAMPP Control Panel.",
        "Buka phpMyAdmin, lalu import file database_smartwaste_monitor.sql.",
        "Pastikan nama database adalah smartwaste_monitor sesuai konfigurasi application/config/database.php.",
        "Buka aplikasi melalui URL http://localhost/smartwaste_monitor/.",
        "Login menggunakan akun demo operator@smartwaste.com dengan password password123, atau buat akun baru melalui halaman register.",
        "Buka frontend React melalui URL http://localhost/smartwaste_monitor/react.",
        "Untuk pengujian API, gunakan base URL http://localhost/smartwaste_monitor/api dan masukkan token dari endpoint login pada header Authorization.",
    ]:
        add_number(doc, item)

    add_heading(doc, "10. Analisis dan Pembahasan", 1)
    add_body(
        doc,
        "Aplikasi telah memenuhi kebutuhan utama Soal D karena sudah menerapkan PHP, MySQL, MVC/HMVC, session, routing, autoload, CRUD, upload file, dashboard, RESTful API, dan frontend React. Data monitoring dibatasi berdasarkan user yang sedang login sehingga setiap operator hanya melihat data miliknya sendiri. Status kondisi tidak diinput manual, tetapi dihitung otomatis dengan logika if/else berdasarkan volume sampah."
    )
    add_body(
        doc,
        "Frontend React berperan sebagai pembuktian bahwa API dapat digunakan oleh aplikasi frontend terpisah. React mengambil data dengan fetch API, menyimpan token dari login API pada localStorage, lalu menggunakan token tersebut untuk mengakses endpoint monitoring."
    )

    add_heading(doc, "11. Kesimpulan", 1)
    add_body(
        doc,
        "Program SmartWaste Monitor telah diselesaikan sesuai kebutuhan remedial dan ketentuan Soal D. Aplikasi sudah memiliki fitur autentikasi, dashboard statistik, CRUD data monitoring sampah, upload foto bukti, klasifikasi status otomatis, file database MySQL, RESTful API untuk pengujian Postman, serta frontend React JS yang terhubung ke API. Dengan melakukan import database terlebih dahulu, aplikasi dapat dijalankan melalui browser lokal pada lingkungan XAMPP."
    )

    add_heading(doc, "12. Lampiran", 1)
    add_table(
        doc,
        ["File atau Folder", "Keterangan"],
        [
            ["database_smartwaste_monitor.sql", "File database MySQL untuk di-import melalui phpMyAdmin."],
            ["application/modules/Traffic", "Modul web untuk dashboard dan CRUD monitoring."],
            ["application/modules/Api", "Modul API untuk pengujian menggunakan Postman."],
            ["application/modules/Traffic/views/react_app.php", "Frontend React JS yang mengambil data dari API menggunakan fetch."],
            ["uploads", "Folder penyimpanan foto bukti monitoring."],
            ["application/config/database.php", "Konfigurasi koneksi database MySQL."],
            ["application/config/routes.php", "Konfigurasi rute web dan API."],
            ["Link repositori GitHub", "........................................................"],
        ],
        [3600, 5760],
    )

    doc.save(OUTPUT)


if __name__ == "__main__":
    build()
