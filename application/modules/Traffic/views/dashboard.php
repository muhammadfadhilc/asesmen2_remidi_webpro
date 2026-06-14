<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard - SmartWaste Monitor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #f4f7f2; color: #172119; }
        .navbar { background: #1f5a35; }
        .stat-card { border: 0; border-radius: 8px; box-shadow: 0 10px 24px rgba(31, 90, 53, .08); }
        .table-card { border: 0; border-radius: 8px; box-shadow: 0 10px 24px rgba(31, 90, 53, .08); }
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

<main class="container py-5">
    <div class="mb-4">
        <h3 class="fw-bold mb-1">Dashboard Pengawasan Kebersihan Kota</h3>
        <p class="text-secondary mb-0">Halo, <strong><?= $this->session->userdata('user_name'); ?></strong>. Berikut ringkasan volume tempat sampah berdasarkan laporan operator.</p>
    </div>

    <div class="row g-3 mb-4">
        <div class="col-md-3">
            <div class="card stat-card p-3 bg-dark text-white">
                <small class="text-white-50 fw-bold text-uppercase">Total Laporan Anda</small>
                <h2 class="fw-bold mt-2 mb-0"><?= $stats['total']; ?></h2>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card stat-card p-3 bg-success text-white">
                <small class="text-white-50 fw-bold text-uppercase">Kondisi Kosong</small>
                <h2 class="fw-bold mt-2 mb-0"><?= $stats['kondisi_1']; ?></h2>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card stat-card p-3 bg-warning text-dark">
                <small class="text-muted fw-bold text-uppercase">Kondisi Penuh</small>
                <h2 class="fw-bold mt-2 mb-0"><?= $stats['kondisi_2']; ?></h2>
            </div>
        </div>
        <div class="col-md-3">
            <div class="card stat-card p-3 bg-danger text-white">
                <small class="text-white-50 fw-bold text-uppercase">Kondisi Overflow</small>
                <h2 class="fw-bold mt-2 mb-0"><?= $stats['kondisi_3']; ?></h2>
            </div>
        </div>
    </div>

    <div class="card table-card p-4 mb-4">
        <div class="d-flex flex-wrap align-items-center justify-content-between gap-2 mb-3">
            <h5 class="fw-bold mb-0">Laporan Terbaru</h5>
            <div class="d-flex gap-2">
                <a href="<?= site_url('react'); ?>" class="btn btn-outline-success">Frontend React</a>
                <a href="<?= site_url('traffic/monitoring/tambah'); ?>" class="btn btn-success">Tambah Laporan</a>
            </div>
        </div>
        <div class="table-responsive">
            <table class="table align-middle mb-0">
                <thead class="table-light">
                    <tr>
                        <th>Lokasi</th>
                        <th>Waktu</th>
                        <th>Volume</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <?php if (empty($records)): ?>
                        <tr><td colspan="4" class="text-center text-muted py-4">Belum ada laporan.</td></tr>
                    <?php else: foreach (array_slice($records, 0, 5) as $row): ?>
                        <tr>
                            <td class="fw-semibold"><?= $row->lokasi_tempat_sampah; ?></td>
                            <td><?= date('d M Y, H:i', strtotime($row->waktu_monitoring)); ?> WIB</td>
                            <td><?= $row->volume_sampah; ?>%</td>
                            <td>
                                <?php
                                $badge = 'bg-success';
                                if ($row->status_kondisi === 'Overflow') $badge = 'bg-danger';
                                elseif ($row->status_kondisi === 'Penuh') $badge = 'bg-warning text-dark';
                                ?>
                                <span class="badge <?= $badge; ?>"><?= $row->status_kondisi; ?></span>
                            </td>
                        </tr>
                    <?php endforeach; endif; ?>
                </tbody>
            </table>
        </div>
    </div>

    <a href="<?= site_url('traffic/monitoring'); ?>" class="btn btn-outline-success">Buka Semua Data</a>
</main>
</body>
</html>
