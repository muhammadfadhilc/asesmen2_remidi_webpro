from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


OUTPUT = "Laporan_Final_Remedial_SmartWaste_Monitor.docx"
ASSET_DIR = Path("laporan_assets")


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
    for margin, value in [("top", top), ("start", start), ("bottom", bottom), ("end", end)]:
        node = tc_mar.find(qn(f"w:{margin}"))
        if node is None:
            node = OxmlElement(f"w:{margin}")
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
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
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell)
            tc_pr = cell._tc.get_or_add_tcPr()
            tc_w = tc_pr.find(qn("w:tcW"))
            if tc_w is None:
                tc_w = OxmlElement("w:tcW")
                tc_pr.append(tc_w)
            tc_w.set(qn("w:w"), str(widths[idx]))
            tc_w.set(qn("w:type"), "dxa")


def add_page_number(section):
    paragraph = section.footer.paragraphs[0]
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("Halaman ")
    run.font.size = Pt(9)
    run.font.color.rgb = RGBColor(85, 85, 85)
    begin = OxmlElement("w:fldChar")
    begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = "PAGE"
    end = OxmlElement("w:fldChar")
    end.set(qn("w:fldCharType"), "end")
    run._r.append(begin)
    run._r.append(instr)
    run._r.append(end)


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


def body(doc, text, justify=True):
    p = doc.add_paragraph(text)
    p.style = doc.styles["Normal"]
    if justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p


def bullet(doc, text):
    p = doc.add_paragraph(text, style="List Bullet")
    p.paragraph_format.space_after = Pt(4)
    return p


def number(doc, text):
    p = doc.add_paragraph(text, style="List Number")
    p.paragraph_format.space_after = Pt(4)
    return p


def table(doc, headers, rows, widths):
    tbl = doc.add_table(rows=1, cols=len(headers))
    tbl.style = "Table Grid"
    for idx, header in enumerate(headers):
        cell = tbl.rows[0].cells[idx]
        set_cell_shading(cell, "F2F4F7")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(header)
        r.bold = True
        r.font.size = Pt(10)
    for row in rows:
        cells = tbl.add_row().cells
        for idx, value in enumerate(row):
            p = cells[idx].paragraphs[0]
            r = p.add_run(value)
            r.font.size = Pt(10)
    set_table_geometry(tbl, widths)
    doc.add_paragraph()
    return tbl


def caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(85, 85, 85)


def picture(doc, filename, caption_text, width=6.35):
    path = ASSET_DIR / filename
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    run.add_picture(str(path), width=Inches(width))
    caption(doc, caption_text)


def cover(doc):
    for _ in range(3):
        doc.add_paragraph()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("LAPORAN Remedial")
    r.bold = True
    r.font.size = Pt(26)
    r.font.color.rgb = RGBColor.from_string("0B2545")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("ASESMEN 2")
    r.bold = True
    r.font.size = Pt(22)
    r.font.color.rgb = RGBColor.from_string("1F5A35")

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("SmartWaste Monitor")
    r.bold = True
    r.font.size = Pt(18)

    doc.add_paragraph()
    table(
        doc,
        ["Keterangan", "Isi"],
        [
            ["Nama", "........................................................"],
            ["NIM", "........................................................"],
            ["Kelas", "........................................................"],
            ["Mata Kuliah", "Pemrograman Web"],
            ["Judul Studi Kasus", "Sistem Monitoring Sampah Kota Berbasis Web untuk Smart City"],
        ],
        [2500, 6860],
    )
    doc.add_page_break()


def build():
    doc = Document()
    configure_styles(doc)
    section = doc.sections[0]
    header = section.header.paragraphs[0]
    header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    header_run = header.add_run("Laporan Remedial - SmartWaste Monitor")
    header_run.font.size = Pt(9)
    header_run.font.color.rgb = RGBColor(85, 85, 85)
    add_page_number(section)

    cover(doc)

    doc.add_heading("Tujuan Praktikum", 1)
    for item in [
        "Mahasiswa mampu mengimplementasikan arsitektur Model-View-Controller (MVC) menggunakan framework CodeIgniter 3 dengan pendekatan HMVC.",
        "Mahasiswa mampu merancang dan membuat RESTful API untuk operasi CRUD data monitoring sampah kota menggunakan format JSON dan HTTP Method GET, POST, PUT, PATCH, dan DELETE.",
        "Mahasiswa mampu mengimplementasikan keamanan autentikasi API menggunakan JSON Web Token (JWT).",
        "Mahasiswa mampu menghubungkan frontend React JS dengan backend RESTful API menggunakan fetch API.",
        "Mahasiswa memahami logika otomatisasi status kondisi sampah menggunakan conditional logic PHP.",
    ]:
        number(doc, item)

    doc.add_heading("Alat dan Bahan", 1)
    table(
        doc,
        ["Jenis", "Keterangan"],
        [
            ["Perangkat Keras", "Laptop atau komputer PC."],
            ["Web Server Stack", "XAMPP dengan Apache Web Server dan MySQL/MariaDB."],
            ["Database Tool", "phpMyAdmin untuk membuat dan mengimpor database."],
            ["Backend Framework", "PHP dengan CodeIgniter 3 dan struktur HMVC."],
            ["Frontend Library", "React JS melalui CDN, Bootstrap, dan Fetch API."],
            ["Text Editor", "Visual Studio Code atau editor sejenis."],
            ["API Client", "Postman untuk pengujian endpoint API."],
        ],
        [2500, 6860],
    )

    doc.add_heading("Langkah-Langkah Praktikum", 1)
    doc.add_heading("Langkah 1: Setup Proyek dan Database", 2)
    for item in [
        "Membuat folder proyek dengan nama smartwaste_monitor di direktori htdocs.",
        "Membuat database MySQL bernama smartwaste_monitor melalui phpMyAdmin.",
        "Mengimpor file database_smartwaste_monitor.sql yang berisi tabel users dan monitoring.",
        "Mengatur koneksi database pada application/config/database.php agar menggunakan database smartwaste_monitor.",
    ]:
        number(doc, item)

    doc.add_heading("Langkah 2: Pembuatan Backend MVC", 2)
    for item in [
        "Membuat modul Traffic untuk halaman web klasik, dashboard, autentikasi, dan CRUD monitoring.",
        "Membuat model Monitoring_model.php untuk query SELECT, INSERT, UPDATE, DELETE, dan statistik.",
        "Membuat controller Auth.php untuk registrasi, login, logout, dan session.",
        "Membuat controller Monitoring.php untuk CRUD, upload foto, validasi input, dan klasifikasi status otomatis.",
        "Membuat view login, register, dashboard, list monitoring, dan form tambah/edit.",
    ]:
        number(doc, item)

    doc.add_heading("Langkah 3: Pembuatan RESTful API", 2)
    for item in [
        "Membuat modul Api untuk endpoint autentikasi dan monitoring.",
        "Membuat Api/Auth.php untuk register, login, logout, dan profile checking melalui /api/auth/me.",
        "Membuat Api/Monitoring.php untuk endpoint GET, POST, PUT/PATCH, dan DELETE.",
        "Menggunakan JWT pada header Authorization: Bearer <token> untuk membatasi akses data.",
        "Menghubungkan API ke database yang sama dengan aplikasi web.",
    ]:
        number(doc, item)

    doc.add_heading("Langkah 4: Pembuatan Frontend React JS", 2)
    for item in [
        "Membuat route /react yang memuat frontend React JS.",
        "Membuat form login/register API pada React.",
        "Menyimpan token JWT ke localStorage setelah login berhasil.",
        "Mengambil data monitoring dan statistik dari endpoint API menggunakan fetch.",
        "Membuat fitur tambah, edit, hapus, dan refresh data monitoring melalui API.",
    ]:
        number(doc, item)

    doc.add_page_break()
    doc.add_heading("Hasil dan Dokumentasi Program", 1)
    body(doc, "Bagian ini berisi dokumentasi tampilan aplikasi yang diambil dari proyek SmartWaste Monitor yang berjalan pada localhost.")
    picture(doc, "01_login.png", "Gambar 1. Halaman login web klasik SmartWaste Monitor")
    picture(doc, "02_register.png", "Gambar 2. Halaman registrasi operator")
    picture(doc, "03_dashboard.png", "Gambar 3. Dashboard statistik monitoring sampah")
    picture(doc, "04_monitoring_list.png", "Gambar 4. Tabel CRUD monitoring sampah dan file bukti")
    picture(doc, "05_form_tambah.png", "Gambar 5. Form tambah monitoring dengan upload foto")
    picture(doc, "06_react_login.png", "Gambar 6. Halaman login frontend React")
    picture(doc, "07_react_dashboard.png", "Gambar 7. Frontend React setelah login dan mengambil data dari API", width=6.0)

    doc.add_page_break()
    doc.add_heading("Dokumentasi Kode Program", 1)
    body(doc, "Bagian ini menunjukkan potongan kode penting yang membuktikan pemenuhan ketentuan soal.")
    picture(doc, "08_routing.png", "Gambar 8. Routing web klasik, React, dan RESTful API")
    picture(doc, "09_status_logic.png", "Gambar 9. Logika otomatis status Kosong, Penuh, dan Overflow")
    picture(doc, "10_model_query.png", "Gambar 10. Query model dan filter data berdasarkan user login")
    picture(doc, "11_api_response.png", "Gambar 11. Contoh response JSON endpoint statistik API")
    picture(doc, "12_react_fetch.png", "Gambar 12. Integrasi React JS menggunakan fetch API")
    picture(doc, "13_sql_schema.png", "Gambar 13. Struktur database MySQL smartwaste_monitor")

    doc.add_heading("Analisis dan Pembahasan", 1)
    doc.add_heading("A. Konsep MVC", 2)
    body(doc, "Aplikasi menggunakan pola MVC/HMVC pada CodeIgniter 3. Model bertugas mengelola query database, View bertugas menampilkan HTML/CSS kepada pengguna, dan Controller menjadi penghubung antara input pengguna, proses bisnis, session, upload file, serta pemanggilan model.")
    doc.add_heading("B. Otomatisasi Status Kondisi Sampah", 2)
    body(doc, "Status kondisi sampah tidak diinput manual. Sistem menentukan status dengan logika if/else berdasarkan volume_sampah: 0 sampai 40 persen menjadi Kosong, 41 sampai 80 persen menjadi Penuh, dan lebih dari 80 persen menjadi Overflow. Dengan aturan ini, hasil klasifikasi menjadi konsisten.")
    doc.add_heading("C. RESTful API dan JWT", 2)
    body(doc, "RESTful API menggunakan response JSON dan HTTP Method yang sesuai. Setelah login, sistem menghasilkan token JWT. Token tersebut dikirim oleh React atau Postman melalui header Authorization. Backend memverifikasi token sebelum mengizinkan akses data monitoring.")
    doc.add_heading("D. Frontend React JS", 2)
    body(doc, "Frontend React JS terhubung dengan backend melalui fetch API. React dapat login, mengambil statistik, mengambil daftar monitoring, menambahkan data dengan upload file, memperbarui data, dan menghapus data tanpa menggunakan halaman web klasik.")

    doc.add_heading("Kesimpulan", 1)
    for item in [
        "Aplikasi SmartWaste Monitor telah memenuhi ketentuan PHP, MySQL, MVC, session, CRUD, upload file, routing, dan RESTful API.",
        "Dashboard berhasil menampilkan total monitoring, jumlah status Kosong, Penuh, Overflow, serta data terbaru milik user login.",
        "RESTful API berhasil digunakan untuk integrasi frontend React JS dan pengujian Postman.",
        "Frontend React JS menjadi bukti bahwa API dapat digunakan oleh tampilan modern berbasis JavaScript.",
        "File database_smartwaste_monitor.sql dapat diimpor ke phpMyAdmin untuk menjalankan aplikasi secara lokal.",
    ]:
        number(doc, item)

    doc.add_heading("Lampiran", 1)
    table(
        doc,
        ["Lampiran", "Keterangan"],
        [
            ["Link repositori GitHub", "........................................................"],
            ["URL web klasik", "http://localhost/smartwaste_monitor/"],
            ["URL frontend React", "http://localhost/smartwaste_monitor/react"],
            ["Base URL API", "http://localhost/smartwaste_monitor/api"],
            ["Akun demo", "operator@smartwaste.com / password123"],
            ["File database", "database_smartwaste_monitor.sql"],
        ],
        [3000, 6360],
    )

    doc.save(OUTPUT)


if __name__ == "__main__":
    build()
