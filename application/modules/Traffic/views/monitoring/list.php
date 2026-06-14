<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Data Monitoring - SmartWaste Monitor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #f4f7f2; color: #172119; }
        .navbar { background: #1f5a35; }
        .content-card { border: 0; border-radius: 8px; box-shadow: 0 10px 24px rgba(31, 90, 53, .08); }
        .photo { width: 90px; height: 60px; object-fit: cover; }
    </style>
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark py-3">
    <div class="container">
        <a class="navbar-brand fw-bold" href="<?= site_url('traffic/dashboard'); ?>">SmartWaste Monitor</a>
        <div class="d-flex gap-2">
            <a href="<?= site_url('traffic/dashboard'); ?>" class="btn btn-sm btn-light">Dashboard</a>
            <a href="<?= site_url('react'); ?>" class="btn btn-sm btn-outline-light">React</a>
            <a href="<?= site_url('traffic/auth/logout'); ?>" class="btn btn-sm btn-outline-light">Logout</a>
        </div>
    </div>
</nav>

<main class="container py-5">
    <?php if($this->session->flashdata('sukses')): ?>
        <div class="alert alert-success border-0 mb-4"><?= $this->session->flashdata('sukses'); ?></div>
    <?php endif; ?>
    <?php if($this->session->flashdata('error')): ?>
        <div class="alert alert-danger border-0 mb-4"><?= $this->session->flashdata('error'); ?></div>
    <?php endif; ?>

    <div class="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4">
        <div>
            <h3 class="fw-bold text-dark mb-1">Manajemen Monitoring Sampah Kota</h3>
            <p class="text-secondary small mb-0">Daftar kapasitas volume Tempat Pembuangan Sampah (TPS).</p>
        </div>
        <a href="<?= site_url('traffic/monitoring/tambah'); ?>" class="btn btn-success px-4">Tambah Data Baru</a>
    </div>

    <div class="card content-card p-3">
        <div class="table-responsive">
            <table class="table align-middle table-hover mb-0">
                <thead class="table-light">
                    <tr>
                        <th>No</th>
                        <th>Foto Bukti TPS</th>
                        <th>Lokasi Tempat Sampah</th>
                        <th>Waktu Monitoring</th>
                        <th>Volume Terisi</th>
                        <th>Status Kondisi</th>
                        <th>Deskripsi Lapangan</th>
                        <th>Aksi</th>
                    </tr>
                </thead>
                <tbody>
                    <?php if(empty($records)): ?>
                        <tr><td colspan="8" class="text-center py-5 text-muted">Belum ada rekaman laporan masuk.</td></tr>
                    <?php else: $no = 1; foreach($records as $row): ?>
                        <tr>
                            <td><?= $no++; ?></td>
                            <td>
                                <?php if($row->foto_bukti): ?>
                                    <img src="<?= base_url('uploads/'.$row->foto_bukti); ?>" class="rounded photo" alt="Foto TPS">
                                    <div class="small mt-1">
                                        <a href="<?= base_url('uploads/'.$row->foto_bukti); ?>" target="_blank"><?= $row->foto_bukti; ?></a>
                                    </div>
                                <?php else: ?>
                                    <span class="text-secondary small">Tidak ada</span>
                                <?php endif; ?>
                            </td>
                            <td class="fw-semibold text-dark"><?= $row->lokasi_tempat_sampah; ?></td>
                            <td><?= date('d M Y, H:i', strtotime($row->waktu_monitoring)); ?> WIB</td>
                            <td><?= $row->volume_sampah; ?>%</td>
                            <td>
                                <?php
                                $badge = 'bg-success text-white';
                                if ($row->status_kondisi === 'Overflow') $badge = 'bg-danger text-white';
                                elseif ($row->status_kondisi === 'Penuh') $badge = 'bg-warning text-dark';
                                ?>
                                <span class="badge <?= $badge; ?> rounded-pill px-3 py-2"><?= $row->status_kondisi; ?></span>
                            </td>
                            <td class="text-muted small"><?= $row->deskripsi ? $row->deskripsi : '-'; ?></td>
                            <td class="text-nowrap">
                                <a href="<?= site_url('traffic/monitoring/edit/'.$row->id); ?>" class="btn btn-sm btn-outline-warning">Edit</a>
                                <a href="<?= site_url('traffic/monitoring/hapus/'.$row->id); ?>" class="btn btn-sm btn-outline-danger" onclick="return confirm('Apakah anda yakin ingin menghapus data ini?');">Hapus</a>
                            </td>
                        </tr>
                    <?php endforeach; endif; ?>
                </tbody>
            </table>
        </div>
    </div>
</main>
</body>
</html>
