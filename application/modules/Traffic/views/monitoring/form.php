<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><?= isset($record) ? 'Edit' : 'Tambah'; ?> Laporan - SmartWaste Monitor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #f4f7f2; color: #172119; }
        .navbar { background: #1f5a35; }
        .form-card { border: 0; border-radius: 8px; box-shadow: 0 10px 24px rgba(31, 90, 53, .08); }
    </style>
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark py-3">
    <div class="container">
        <a class="navbar-brand fw-bold" href="<?= site_url('traffic/dashboard'); ?>">SmartWaste Monitor</a>
        <div class="d-flex gap-2">
            <a href="<?= site_url('traffic/monitoring'); ?>" class="btn btn-sm btn-light">Data Monitoring</a>
            <a href="<?= site_url('traffic/auth/logout'); ?>" class="btn btn-sm btn-outline-light">Logout</a>
        </div>
    </div>
</nav>

<main class="container py-5" style="max-width: 760px;">
    <div class="card form-card p-4 bg-white">
        <h4 class="fw-bold text-success mb-1"><?= isset($record) ? 'Edit Pelaporan Kondisi TPS' : 'Catat Laporan Kondisi TPS'; ?></h4>
        <p class="text-secondary small mb-4">Isi data kontrol kebersihan lingkungan dan unggah foto bukti kondisi TPS.</p>

        <?php if($this->session->flashdata('error')): ?>
            <div class="alert alert-danger border-0 small mb-3"><?= $this->session->flashdata('error'); ?></div>
        <?php endif; ?>

        <form action="<?= isset($record) ? site_url('traffic/monitoring/edit/'.$record->id) : site_url('traffic/monitoring/tambah'); ?>" method="POST" enctype="multipart/form-data">
            <div class="mb-3">
                <label class="form-label fw-bold">Lokasi Tempat Sampah</label>
                <input type="text" name="lokasi_tempat_sampah" class="form-control" placeholder="Contoh: TPS Pasar Induk, Jalan Merdeka"
                       value="<?= isset($record) ? $record->lokasi_tempat_sampah : ''; ?>" required autocomplete="off">
            </div>

            <div class="row mb-3">
                <div class="col-md-6">
                    <label class="form-label fw-bold">Waktu Pengamatan</label>
                    <input type="datetime-local" name="waktu_monitoring" class="form-control"
                           value="<?= isset($record) ? date('Y-m-d\TH:i', strtotime($record->waktu_monitoring)) : date('Y-m-d\TH:i'); ?>" required>
                </div>
                <div class="col-md-6">
                    <label class="form-label fw-bold">Volume Sampah Terisi (%)</label>
                    <input type="number" name="volume_sampah" class="form-control" placeholder="Rentang 0 - 100" min="0" max="100"
                           value="<?= isset($record) ? $record->volume_sampah : '0'; ?>" required>
                </div>
            </div>

            <div class="mb-3">
                <label class="form-label fw-bold">Rincian Deskripsi Keadaan</label>
                <textarea name="deskripsi" class="form-control" rows="3" placeholder="Tambahkan catatan keluhan warga atau kondisi lingkungan sekitar..."><?= isset($record) ? $record->deskripsi : ''; ?></textarea>
            </div>

            <div class="mb-4">
                <label class="form-label fw-bold">Unggah Foto Bukti Kondisi TPS</label>
                <input type="file" name="foto_bukti" class="form-control" accept="image/png,image/jpeg" <?= isset($record) ? '' : 'required'; ?>>

                <?php if(isset($record) && $record->foto_bukti): ?>
                    <div class="mt-3">
                        <img src="<?= base_url('uploads/'.$record->foto_bukti); ?>" class="rounded border shadow-sm" width="140" alt="Foto TPS saat ini">
                    </div>
                <?php endif; ?>
            </div>

            <div class="d-flex align-items-center gap-2">
                <button type="submit" class="btn btn-success px-4">Simpan Laporan</button>
                <a href="<?= site_url('traffic/monitoring'); ?>" class="btn btn-outline-secondary">Kembali</a>
            </div>
        </form>
    </div>
</main>
</body>
</html>
