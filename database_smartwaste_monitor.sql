CREATE DATABASE IF NOT EXISTS `smartwaste_monitor`
  DEFAULT CHARACTER SET utf8mb4
  COLLATE utf8mb4_general_ci;

USE `smartwaste_monitor`;

CREATE TABLE IF NOT EXISTS `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nama` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

CREATE TABLE IF NOT EXISTS `monitoring` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `lokasi_tempat_sampah` varchar(150) NOT NULL,
  `waktu_monitoring` datetime NOT NULL,
  `volume_sampah` int(11) NOT NULL,
  `status_kondisi` enum('Kosong','Penuh','Overflow') NOT NULL,
  `deskripsi` text DEFAULT NULL,
  `foto_bukti` varchar(255) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `unique_user_lokasi_waktu` (`user_id`, `lokasi_tempat_sampah`, `waktu_monitoring`),
  KEY `idx_monitoring_user_id` (`user_id`),
  KEY `idx_monitoring_waktu` (`waktu_monitoring`),
  CONSTRAINT `fk_monitoring_users`
    FOREIGN KEY (`user_id`) REFERENCES `users` (`id`)
    ON DELETE CASCADE
    ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

INSERT INTO `users` (`nama`, `email`, `password`) VALUES
('Operator Demo', 'operator@smartwaste.com', '$2y$10$TQvdzlD3fgPSGta5TjpY4Of4Z3vW9OE0hRBsFASvMb0DNcBFPcBDS')
ON DUPLICATE KEY UPDATE `nama` = VALUES(`nama`);

INSERT INTO `monitoring`
(`user_id`, `lokasi_tempat_sampah`, `waktu_monitoring`, `volume_sampah`, `status_kondisi`, `deskripsi`, `foto_bukti`)
SELECT `id`, 'TPS Pasar Induk', '2026-06-13 08:30:00', 35, 'Kosong', 'Volume masih aman, petugas cukup melakukan pemantauan rutin.', 'foto_1780502021_6a204e0583eab.png'
FROM `users`
WHERE `email` = 'operator@smartwaste.com'
ON DUPLICATE KEY UPDATE `lokasi_tempat_sampah` = VALUES(`lokasi_tempat_sampah`);

INSERT INTO `monitoring`
(`user_id`, `lokasi_tempat_sampah`, `waktu_monitoring`, `volume_sampah`, `status_kondisi`, `deskripsi`, `foto_bukti`)
SELECT `id`, 'TPS Taman Kota', '2026-06-13 10:00:00', 68, 'Penuh', 'Perlu dijadwalkan pengangkutan pada shift berikutnya.', 'foto_1780541652_6a20e8d481fc0.png'
FROM `users`
WHERE `email` = 'operator@smartwaste.com'
ON DUPLICATE KEY UPDATE `lokasi_tempat_sampah` = VALUES(`lokasi_tempat_sampah`);
