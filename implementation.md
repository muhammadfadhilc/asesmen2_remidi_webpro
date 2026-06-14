# 🗺️ PANDUAN PETA MODIFIKASI MODUL (CONTEKAN UMUM UJIAN)

Panduan ini dirancang agar Anda bisa mengubah projek `smarttraffic_ci3` ini ke **topik apa saja** saat ujian nanti. 

Caranya sangat mudah: 
1.  Buka file yang ingin diubah di editor Anda.
2.  Tekan **Ctrl + F** (pencarian) dan ketik simbol bendera: **`🚩`**.
3.  Ubah bagian yang ditandai oleh **`🚩`** tersebut sesuai dengan tabel pemetaan di bawah ini.

---

## 📋 1. TABEL PEMETAAN VARIABEL UJIAN
Sebelum mulai mengoding, tulislah pemetaan variabel Anda di kertas/notepad sesuai soal ujian:

| Nama Asli di Template | Peran Variabel | Contoh Topik Baru (Misal: Perpustakaan) |
| :--- | :--- | :--- |
| **`monitoring`** | Nama Tabel Utama di MySQL | **`buku`** |
| **`lokasi_cctv`** | Kolom Teks Utama (varchar) | **`judul_buku`** |
| **`waktu_monitoring`** | Kolom Waktu (datetime-local) | **`tanggal_terbit`** |
| **`jumlah_kendaraan`** | Kolom Angka/Nilai (integer) | **`jumlah_halaman`** |
| **`status_kemacetan`** | Kolom Status Klasifikasi Otomatis | **`kategori_tebal`** (Tebal / Tipis) |
| **`deskripsi`** | Kolom Keterangan Opsional (text) | **`deskripsi`** / **`sinopsis`** |
| **`foto_bukti`** | Kolom Upload File Gambar (varchar) | **`foto_cover`** |

---

## 🗄️ 2. TEMPLATE FILE DATABASE & CONFIG

### A. SQL Schema Database (`🚩 Ganti semua nama tabel & kolom di sini`)
```sql
-- 🚩 Ganti 'smart_traffic' dengan nama database ujianmu
CREATE DATABASE IF NOT EXISTS `smart_traffic`;
USE `smart_traffic`;

-- Tabel Users (Biarkan tetap sama untuk sistem login)
CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nama` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL UNIQUE,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

-- 🚩 Ganti 'monitoring' dengan nama tabel barumu
-- 🚩 Ganti nama kolom di bawah sesuai tabel pemetaanmu
CREATE TABLE `monitoring` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `lokasi_cctv` varchar(150) NOT NULL,
  `waktu_monitoring` datetime NOT NULL,
  `jumlah_kendaraan` int(11) NOT NULL,
  `status_kemacetan` varchar(50) NOT NULL,
  `deskripsi` text DEFAULT NULL,
  `foto_bukti` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  FOREIGN KEY (`user_id`) REFERENCES `users`(`id`) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

---

## 💾 3. MODEL FILE (`application/modules/Traffic/models/Monitoring_model.php`)
Cari bendera **`🚩`** untuk mengubah nama tabel dan perhitungan statistik di dashboard:

```php
<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Monitoring_model extends CI_Model {

    // 🚩 UBAH: Sesuaikan dengan nama tabel barumu di database
    private $table = 'monitoring'; 

    public function __construct()
    {
        parent::__construct();
        $this->load->database();
    }

    public function get_all()
    {
        // 🚩 UBAH: Sesuaikan pengurutan kolom waktu/tanggal
        $this->db->order_by('waktu_monitoring', 'DESC');
        return $this->db->get($this->table)->result();
    }

    public function get_by_id($id)
    {
        return $this->db->get_where($this->table, ['id' => $id])->row();
    }

    public function insert($data)
    {
        return $this->db->insert($this->table, $data);
    }

    public function update($id, $data)
    {
        $this->db->where('id', $id);
        return $this->db->update($this->table, $data);
    }

    public function delete($id)
    {
        $this->db->where('id', $id);
        return $this->db->delete($this->table);
    }

    // Perhitungan Statistik di Dashboard
    public function get_stats()
    {
        $total = $this->db->count_all_results($this->table);
        
        // 🚩 UBAH: Ganti 'status_kemacetan' dan nilainya ('Macet', 'Lancar', dll) sesuai logika barumu
        $this->db->where('status_kemacetan', 'Macet');
        $kondisi_1 = $this->db->count_all_results($this->table);
        
        $this->db->where('status_kemacetan', 'Lancar');
        $kondisi_2 = $this->db->count_all_results($this->table);

        // 🚩 UBAH: Key array dikembalikan untuk ditampilkan di View Dashboard
        return [
            'total' => $total,
            'kondisi_1' => $kondisi_1,
            'kondisi_2' => $kondisi_2
        ];
    }
}
```

---

## 🎛️ 4. CONTROLLER FILE (`application/modules/Traffic/controllers/Monitoring.php`)
Cari bendera **`🚩`** untuk menyesuaikan validasi input, logika klasifikasi otomatis, dan nama upload berkas:

```php
<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Monitoring extends MX_Controller {

    public function __construct()
    {
        parent::__construct();
        $this->load->model('Monitoring_model');
        $this->load->library('session');
        $this->load->helper(['url', 'form']);

        if (!$this->session->userdata('user_id')) {
            $_SESSION['error'] = 'Anda harus masuk terlebih dahulu.';
            redirect('traffic/auth/login');
        }
    }

    public function index()
    {
        $data['records'] = $this->Monitoring_model->get_all();
        $this->load->view('monitoring/list', $data);
    }

    public function tambah()
    {
        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            // 🚩 UBAH: Sesuaikan nama field input dari form HTML
            $input_1 = $this->input->post('lokasi_cctv');
            $input_2 = $this->input->post('waktu_monitoring');
            $input_3 = (int)$this->input->post('jumlah_kendaraan');
            $input_4 = $this->input->post('deskripsi');

            // 🚩 UBAH: Validasi field wajib
            if (empty($input_1) || empty($input_2)) {
                $_SESSION['error'] = 'Field utama wajib diisi.';
                redirect('traffic/monitoring/tambah');
            }

            // 🚩 UBAH: TULIS LOGIKA KONDISI ASESMEN DI SINI
            // Contoh: jika nilai angka diatas 20 maka status "Macet", jika tidak "Lancar"
            $status_hasil = 'Lancar';
            if ($input_3 > 20) {
                $status_hasil = 'Macet';
            }

            // 🚩 UBAH: Petakan field dengan nama kolom di database Anda
            $simpan_data = [
                'user_id' => $this->session->userdata('user_id'),
                'lokasi_cctv' => htmlspecialchars($input_1),
                'waktu_monitoring' => $input_2,
                'jumlah_kendaraan' => $input_3,
                'status_kemacetan' => $status_hasil,
                'deskripsi' => htmlspecialchars($input_4)
            ];

            // Proses Upload Foto/Berkas
            // 🚩 UBAH: Ganti 'foto_bukti' dengan nama input file HTML-mu
            if (!empty($_FILES['foto_bukti']['name'])) {
                $config['upload_path']   = './uploads/';
                $config['allowed_types'] = 'gif|jpg|png|jpeg';
                $config['max_size']      = 2048;
                $config['file_name']     = 'bukti_' . time() . '_' . uniqid(); // Awalan nama file bebas
                
                if (!is_dir($config['upload_path'])) {
                    mkdir($config['upload_path'], 0755, true);
                }

                $this->load->library('upload', $config);
                if ($this->upload->do_upload('foto_bukti')) {
                    // 🚩 UBAH: Key database penampung file
                    $simpan_data['foto_bukti'] = $this->upload->data('file_name');
                } else {
                    $_SESSION['error'] = 'Gagal upload file: ' . $this->upload->display_errors('', '');
                    redirect('traffic/monitoring/tambah');
                }
            } else {
                $_SESSION['error'] = 'File/Foto wajib diunggah.';
                redirect('traffic/monitoring/tambah');
            }

            $this->Monitoring_model->insert($simpan_data);
            $_SESSION['sukses'] = 'Data berhasil ditambahkan!';
            redirect('traffic/monitoring');
        }

        $this->load->view('monitoring/form');
    }

    public function edit($id)
    {
        $record = $this->Monitoring_model->get_by_id($id);
        if (!$record || $record->user_id != $this->session->userdata('user_id')) {
            $_SESSION['error'] = 'Akses ditolak.';
            redirect('traffic/monitoring');
        }

        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            // 🚩 UBAH: Sesuaikan nama field input dari form HTML
            $input_1 = $this->input->post('lokasi_cctv');
            $input_2 = $this->input->post('waktu_monitoring');
            $input_3 = (int)$this->input->post('jumlah_kendaraan');
            $input_4 = $this->input->post('deskripsi');

            if (empty($input_1) || empty($input_2)) {
                $_SESSION['error'] = 'Field utama wajib diisi.';
                redirect('traffic/monitoring/edit/' . $id);
            }

            // 🚩 UBAH: Tulis kembali logika penentuan status
            $status_hasil = 'Lancar';
            if ($input_3 > 20) {
                $status_hasil = 'Macet';
            }

            // 🚩 UBAH: Petakan field dengan nama kolom database
            $update_data = [
                'lokasi_cctv' => htmlspecialchars($input_1),
                'waktu_monitoring' => $input_2,
                'jumlah_kendaraan' => $input_3,
                'status_kemacetan' => $status_hasil,
                'deskripsi' => htmlspecialchars($input_4)
            ];

            // 🚩 UBAH: Ganti 'foto_bukti' dengan nama input file HTML-mu
            if (!empty($_FILES['foto_bukti']['name'])) {
                $config['upload_path']   = './uploads/';
                $config['allowed_types'] = 'gif|jpg|png|jpeg';
                $config['max_size']      = 2048;
                $config['file_name']     = 'bukti_' . time() . '_' . uniqid();

                $this->load->library('upload', $config);
                if ($this->upload->do_upload('foto_bukti')) {
                    // Hapus file lama di server agar tidak menumpuk
                    // 🚩 UBAH: Sesuaikan '$record->foto_bukti' dengan kolom tabel gambarmu
                    $old_file = FCPATH . 'uploads/' . $record->foto_bukti;
                    if (file_exists($old_file) && is_file($old_file)) {
                        unlink($old_file);
                    }
                    // 🚩 UBAH: Key database penampung file
                    $update_data['foto_bukti'] = $this->upload->data('file_name');
                } else {
                    $_SESSION['error'] = 'Gagal upload file baru: ' . $this->upload->display_errors('', '');
                    redirect('traffic/monitoring/edit/' . $id);
                }
            }

            $this->Monitoring_model->update($id, $update_data);
            $_SESSION['sukses'] = 'Data berhasil diperbarui!';
            redirect('traffic/monitoring');
        }

        $data['record'] = $record;
        $this->load->view('monitoring/form', $data);
    }

    public function hapus($id)
    {
        $record = $this->Monitoring_model->get_by_id($id);
        if (!$record || $record->user_id != $this->session->userdata('user_id')) {
            $_SESSION['error'] = 'Akses ditolak.';
            redirect('traffic/monitoring');
        }

        // 🚩 UBAH: Sesuaikan kolom '$record->foto_bukti'
        $file_path = FCPATH . 'uploads/' . $record->foto_bukti;
        if (file_exists($file_path) && is_file($file_path)) {
            unlink($file_path);
        }

        $this->Monitoring_model->delete($id);
        $_SESSION['sukses'] = 'Data berhasil dihapus!';
        redirect('traffic/monitoring');
    }
}
```

---

## 📺 5. VIEW LIST DATA (`application/modules/Traffic/views/monitoring/list.php`)
Cari bendera **`🚩`** untuk menyesuaikan penulisan teks tabel header, pencetakan data, dan kelas warna status:

```php
<!-- Bagian Navbar Utama -->
<nav class="navbar navbar-expand-lg navbar-dark py-3">
    <div class="container">
        <!-- 🚩 UBAH: Judul Aplikasi Navbar -->
        <a class="navbar-brand" href="<?= site_url('traffic/dashboard'); ?>">SmartTraffic Cam</a>
        ...
    </div>
</nav>

<div class="container py-5">
    <!-- Alerts flashdata yang otomatis terhapus native php -->
    <?php if(isset($_SESSION['sukses'])): ?>
        <div class="alert alert-success border-0 bg-success bg-opacity-10 text-success mb-4"><?= $_SESSION['sukses']; ?></div>
        <?php unset($_SESSION['sukses']); ?>
    <?php endif; ?>
    <?php if(isset($_SESSION['error'])): ?>
        <div class="alert alert-danger border-0 bg-danger bg-opacity-10 text-danger mb-4"><?= $_SESSION['error']; ?></div>
        <?php unset($_SESSION['error']); ?>
    <?php endif; ?>

    <!-- Header Tabel -->
    <div class="d-flex align-items-center justify-content-between mb-4">
        <div>
            <!-- 🚩 UBAH: Teks Judul Halaman -->
            <h3 class="fw-bold text-white mb-1">Daftar Telemetri CCTV</h3>
            <p class="text-secondary small">Total ditemukan <?= count($records); ?> data</p>
        </div>
        <a href="<?= site_url('traffic/monitoring/tambah'); ?>" class="btn btn-add">Tambah Data</a>
    </div>

    <!-- Tabel Data -->
    <div class="card-custom">
        <div class="table-responsive">
            <table class="table table-custom mb-0">
                <thead>
                    <tr>
                        <!-- 🚩 UBAH: Judul Kolom Tabel -->
                        <th>No</th>
                        <th>Foto Bukti</th>
                        <th>Lokasi Kamera</th>
                        <th>Waktu Perekaman</th>
                        <th>Jumlah Kendaraan</th>
                        <th>Status Kemacetan</th>
                        <th>Deskripsi</th>
                        <th>Aksi</th>
                    </tr>
                </thead>
                <tbody>
                    <?php if(empty($records)): ?>
                        <tr><td colspan="8" class="text-center py-5">Belum ada data terekam.</td></tr>
                    <?php else: $no = 1; foreach($records as $row): ?>
                        <tr>
                            <td><?= $no++; ?></td>
                            <td>
                                <!-- 🚩 UBAH: Sesuaikan properti kolom gambar di '$row->foto_bukti' -->
                                <?php if($row->foto_bukti): ?>
                                    <img src="<?= base_url('uploads/'.$row->foto_bukti); ?>" class="rounded" width="90" height="60" style="object-fit: cover;">
                                <?php else: ?>
                                    <span class="text-secondary small">Tidak ada</span>
                                <?php endif; ?>
                            </td>
                            <!-- 🚩 UBAH: Sesuaikan properti objek dengan nama kolom tabel database Anda -->
                            <td class="fw-semibold"><?= $row->lokasi_cctv; ?></td>
                            <td><?= date('d M Y, H:i', strtotime($row->waktu_monitoring)); ?> WIB</td>
                            <td><?= $row->jumlah_kendaraan; ?></td>
                            <td>
                                <!-- 🚩 UBAH: Sesuaikan nama status dan pewarnaan kelas badge -->
                                <?php 
                                $badge = 'badge-lancar bg-success';
                                if ($row->status_kemacetan === 'Macet') $badge = 'badge-macet bg-danger';
                                elseif ($row->status_kemacetan === 'Padat') $badge = 'badge-padat bg-warning';
                                ?>
                                <span class="badge <?= $badge; ?> rounded-pill px-3 py-2"><?= $row->status_kemacetan; ?></span>
                            </td>
                            <td><?= $row->deskripsi ? $row->deskripsi : '-'; ?></td>
                            <td>
                                <!-- Tombol Aksi (Hanya muncul jika data ini diinput oleh user yang login saat ini) -->
                                <?php if($row->user_id == $this->session->userdata('user_id')): ?>
                                    <a href="<?= site_url('traffic/monitoring/edit/'.$row->id); ?>" class="btn btn-sm btn-outline-warning">Edit</a>
                                    <a href="<?= site_url('traffic/monitoring/hapus/'.$row->id); ?>" class="btn btn-sm btn-outline-danger" onclick="return confirm('Hapus data ini?');">Hapus</a>
                                <?php else: ?>
                                    <span class="text-secondary small italic">Bukan Milik Anda</span>
                                <?php endif; ?>
                            </td>
                        </tr>
                    <?php endforeach; endif; ?>
                </tbody>
            </table>
        </div>
    </div>
</div>
```

---

## 📝 6. VIEW FORM DATA (`application/modules/Traffic/views/monitoring/form.php`)
Cari bendera **`🚩`** untuk menyesuaikan isian label input dan atribut **`name="..."`** pada tag form:

```php
<div class="container py-5">
    <div class="card-custom">
        <!-- Judul Form Dinamis (Otomatis mendeteksi tambah/edit) -->
        <h4 class="fw-bold text-white mb-1"><?= isset($record) ? 'Edit Data Telemetri' : 'Tambah Data Telemetri'; ?></h4>
        <p class="text-secondary small mb-4">Lengkapi form di bawah ini</p>

        <?php if(isset($_SESSION['error'])): ?>
            <div class="alert alert-danger border-0 bg-danger bg-opacity-10 text-danger small mb-3"><?= $_SESSION['error']; ?></div>
            <?php unset($_SESSION['error']); ?>
        <?php endif; ?>

        <!-- Tag Form Enctype Wajib untuk Upload File -->
        <form action="<?= isset($record) ? site_url('traffic/monitoring/edit/'.$record->id) : site_url('traffic/monitoring/tambah'); ?>" method="POST" enctype="multipart/form-data">
            
            <div class="mb-3">
                <!-- 🚩 UBAH: Judul Label dan atribut name="lokasi_cctv" -->
                <label class="form-label">Lokasi Kamera CCTV</label>
                <input type="text" name="lokasi_cctv" class="form-control" placeholder="Input teks..." 
                       value="<?= isset($record) ? $record->lokasi_cctv : ''; ?>" required autocomplete="off">
            </div>

            <div class="row mb-3">
                <div class="col-md-6">
                    <!-- 🚩 UBAH: Judul Label dan atribut name="waktu_monitoring" -->
                    <label class="form-label">Waktu Perekaman</label>
                    <input type="datetime-local" name="waktu_monitoring" class="form-control" 
                           value="<?= isset($record) ? date('Y-m-d\TH:i', strtotime($record->waktu_monitoring)) : date('Y-m-d\TH:i'); ?>" required>
                </div>
                <div class="col-md-6">
                    <!-- 🚩 UBAH: Judul Label dan atribut name="jumlah_kendaraan" -->
                    <label class="form-label">Jumlah Kendaraan (Unit)</label>
                    <input type="number" name="jumlah_kendaraan" class="form-control" placeholder="0" min="0"
                           value="<?= isset($record) ? $record->jumlah_kendaraan : '0'; ?>" required>
                </div>
            </div>

            <div class="mb-3">
                <!-- 🚩 UBAH: Judul Label dan atribut name="deskripsi" -->
                <label class="form-label">Deskripsi Keadaan</label>
                <textarea name="deskripsi" class="form-control" rows="3" placeholder="Input deskripsi tambahan..."><?= isset($record) ? $record->deskripsi : ''; ?></textarea>
            </div>

            <div class="mb-4">
                <!-- 🚩 UBAH: Judul Label dan atribut name="foto_bukti" -->
                <label class="form-label">Foto Bukti Keadaan (Gambar)</label>
                <input type="file" name="foto_bukti" class="form-control" accept="image/*" <?= isset($record) ? '' : 'required'; ?>>
                
                <!-- Menampilkan file gambar lama saat mode Edit -->
                <?php if(isset($record) && $record->foto_bukti): ?>
                    <div class="mt-3">
                        <img src="<?= base_url('uploads/'.$record->foto_bukti); ?>" class="rounded" width="120">
                    </div>
                <?php endif; ?>
            </div>

            <div class="d-flex align-items-center gap-3">
                <button type="submit" class="btn btn-submit">Simpan Data</button>
                <a href="<?= site_url('traffic/monitoring'); ?>" class="btn btn-outline-secondary">Batal</a>
            </div>
        </form>
    </div>
</div>
```

---

## 📡 7. RESTful API CONTROLLER (`application/modules/Api/controllers/Monitoring.php`)
Cari bendera **`🚩`** untuk menyesuaikan nama input POST/PUT JSON di controller API:

```php
// Pada case 'POST' dan 'PUT' di fungsi handle():
case 'POST':
    // 🚩 UBAH: Sesuaikan nama field input penangkap parameter API
    $val_1 = $this->input->post('lokasi_cctv');
    $val_2 = $this->input->post('waktu_monitoring');
    $val_3 = (int)$this->input->post('jumlah_kendaraan');
    $val_4 = $this->input->post('deskripsi');

    if (empty($val_1) || empty($val_2)) {
        http_response_code(400);
        echo json_encode(['status' => false, 'message' => 'Parameter wajib kosong'], 384);
        exit;
    }

    // 🚩 UBAH: Logika status di API
    $status_api = ($val_3 > 20) ? 'Macet' : 'Lancar';

    // 🚩 UBAH: Petakan field dengan nama kolom database
    $insert_data = [
        'user_id' => $user->id,
        'lokasi_cctv' => htmlspecialchars($val_1),
        'waktu_monitoring' => $val_2,
        'jumlah_kendaraan' => $val_3,
        'status_kemacetan' => $status_api,
        'deskripsi' => htmlspecialchars($val_4)
    ];

    // 🚩 UBAH: Upload gambar di API (nama input: 'foto_bukti')
    if (!empty($_FILES['foto_bukti']['name'])) {
        $config['upload_path']   = './uploads/';
        $config['allowed_types'] = 'gif|jpg|png|jpeg';
        $config['max_size']      = 2048;
        $config['file_name']     = 'bukti_' . time() . '_' . uniqid();

        $this->load->library('upload', $config);
        if ($this->upload->do_upload('foto_bukti')) {
            $insert_data['foto_bukti'] = $this->upload->data('file_name');
        }
    }
    ...
```

---

## 🚀 8. PANDUAN PENGUJIAN API MENGGUNAKAN POSTMAN

Gunakan panduan berikut untuk menguji RESTful API projek ini secara berurutan menggunakan Postman:

### LANGKAH 1: Registrasi Akun Baru (Register)
Membuat akun operator baru untuk digunakan mengakses API.
*   **Method:** `POST`
*   **URL:** `http://localhost/smarttraffic_ci3/index.php/api/auth/register`
*   **Headers:**
    *   Key: `Content-Type` | Value: `application/json`
*   **Body** (Pilih opsi **raw** dan pilih **JSON** di dropdown Postman):
    ```json
    {
      "name": "Operator API",
      "email": "operator_api@gmail.com",
      "password": "password123"
    }
    ```

### LANGKAH 2: Login & Dapatkan Token JWT
Lakukan login untuk memperoleh token akses JWT.
*   **Method:** `POST`
*   **URL:** `http://localhost/smarttraffic_ci3/index.php/api/auth/login`
*   **Headers:**
    *   Key: `Content-Type` | Value: `application/json`
*   **Body** (Pilih opsi **raw** dan pilih **JSON** di dropdown Postman):
    ```json
    {
      "email": "operator_api@gmail.com",
      "password": "password123"
    }
    ```
*   **Response Sukses:**
    ```json
    {
      "status": true,
      "message": "Login berhasil.",
      "token": "eyJhbGciOiJIUzI1Ni..."
    }
    ```
    *Salin nilai `"token"` yang dikembalikan di response.*

---

### 🔑 CARA MENEMPELKAN TOKEN AUTHORIZATION DI POSTMAN (3 METODE ALTERNATIF)

Anda bisa mengirimkan Token JWT dari Langkah 2 dengan memilih salah satu dari 3 cara di bawah ini di aplikasi Postman (gunakan yang paling nyaman):

#### CARA A: Melalui Tab "Authorization" Postman (Sangat Direkomendasikan)
1.  Klik tab **Authorization** (di sebelah tab Headers/Body) pada request Postman Anda.
2.  Di bagian **Type**, pilih dropdown: **Bearer Token**.
3.  Di kolom **Token** yang muncul di sebelah kanan, paste-kan token JWT panjang yang Anda salin dari respon Login.

#### CARA B: Melalui Query String di URL (Paling Cepat / Alternatif Darurat)
Tempelkan token secara langsung di ujung URL request Anda.
*   *Format URL:* `<URL_API>?token=<TOKEN_JWT>`
*   *Contoh:* `http://localhost/smarttraffic_ci3/index.php/api/monitoring?token=eyJhbGciOiJIUzI1Ni...`
*   *(Jika menggunakan cara ini, Anda tidak perlu mengisi Header Authorization maupun Tab Authorization lagi).*

#### CARA C: Melalui Header Kustom "token"
1.  Klik tab **Headers** di Postman.
2.  Tambahkan key kustom baru:
    *   Key: **`token`**
    *   Value: `<TOKEN_JWT>`

---

### LANGKAH 3: Ambil Semua Data (GET)
Melihat seluruh data yang tersimpan di database.
*   **Method:** `GET`
*   **URL:** `http://localhost/smarttraffic_ci3/index.php/api/monitoring`
*   **Authorization:** Kirim token JWT menggunakan salah satu dari 3 Cara (A / B / C) di atas.

### LANGKAH 4: Tambah Data Baru dengan Upload File (POST)
Menambahkan data telemetri baru ke database beserta file bukti gambarnya.
*   **Method:** `POST`
*   **URL:** `http://localhost/smarttraffic_ci3/index.php/api/monitoring`
*   **Authorization:** Kirim token JWT menggunakan salah satu dari 3 Cara (A / B / C) di atas.
*   **Body** (PILIH **form-data** di Postman):
    *   `lokasi_cctv` (Text): `Jalan Asia Afrika KM 2`
    *   `waktu_monitoring` (Text): `2026-06-04 09:30:00`
    *   `jumlah_kendaraan` (Text): `25` (Otomatis berkategori "Macet" karena > 20)
    *   `deskripsi` (Text): `Macet parah karena jam masuk kantor`
    *   `foto_bukti` (File): *(Pilih tipe dropdown menjadi 'File', lalu klik 'Select Files' untuk memilih berkas gambar dari komputermu)*

### LANGKAH 5: Update Data (PUT via POST Spoofing)
Mengubah data tertentu berdasarkan ID.
*   **Method:** `POST`
*   **URL:** `http://localhost/smarttraffic_ci3/index.php/api/monitoring/<ID_DATA>`
*   **Authorization:** Kirim token JWT menggunakan salah satu dari 3 Cara (A / B / C) di atas.
*   **Body** (PILIH **form-data**):
    *   `_method` (Text): `PUT` (Wajib ditulis)
    *   `lokasi_cctv` (Text): `Jalan Asia Afrika Baru`
    *   `jumlah_kendaraan` (Text): `10`

### LANGKAH 6: Hapus Data (DELETE)
Menghapus data tertentu berdasarkan ID.
*   **Method:** `DELETE`
*   **URL:** `http://localhost/smarttraffic_ci3/index.php/api/monitoring/<ID_DATA>`
*   **Authorization:** Kirim token JWT menggunakan salah satu dari 3 Cara (A / B / C) di atas.
