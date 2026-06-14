from pathlib import Path
from textwrap import wrap

from PIL import Image, ImageDraw, ImageFont


ASSET_DIR = Path("laporan_assets")
ASSET_DIR.mkdir(exist_ok=True)


def font(size=20, bold=False):
    candidates = [
        "C:/Windows/Fonts/consola.ttf",
        "C:/Windows/Fonts/calibri.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    if bold:
        candidates = [
            "C:/Windows/Fonts/consolab.ttf",
            "C:/Windows/Fonts/calibrib.ttf",
            "C:/Windows/Fonts/arialbd.ttf",
        ] + candidates
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_code_image(filename, title, code, width=1280):
    title_font = font(30, bold=True)
    code_font = font(20)
    small_font = font(16)
    lines = []
    for raw in code.strip("\n").splitlines():
        if len(raw) <= 92:
            lines.append(raw)
        else:
            indent = len(raw) - len(raw.lstrip(" "))
            prefix = " " * indent
            for part in wrap(raw, 92 - indent):
                lines.append(prefix + part)

    line_height = 28
    height = 120 + (len(lines) * line_height) + 48
    image = Image.new("RGB", (width, height), "#f4f7f2")
    draw = ImageDraw.Draw(image)

    draw.rounded_rectangle([40, 30, width - 40, 88], radius=12, fill="#1f5a35")
    draw.text((64, 43), title, fill="white", font=title_font)

    draw.rounded_rectangle([40, 110, width - 40, height - 35], radius=12, fill="#0d1117")
    draw.text((64, height - 28), "SmartWaste Monitor", fill="#6b7280", font=small_font)

    y = 132
    for idx, line in enumerate(lines, 1):
        draw.text((64, y), f"{idx:02d}", fill="#64748b", font=code_font)
        draw.text((116, y), line, fill="#e5e7eb", font=code_font)
        y += line_height

    image.save(ASSET_DIR / filename)


draw_code_image(
    "08_routing.png",
    "Dokumentasi Routing Web dan API",
    """
$route['default_controller'] = 'Traffic/Dashboard';
$route['react'] = 'Traffic/React/index';
$route['traffic/auth/login'] = 'Traffic/Auth/login';
$route['traffic/auth/register'] = 'Traffic/Auth/register';
$route['traffic/monitoring'] = 'Traffic/Monitoring/index';
$route['traffic/monitoring/tambah'] = 'Traffic/Monitoring/tambah';
$route['traffic/monitoring/edit/(:num)'] = 'Traffic/Monitoring/edit/$1';
$route['traffic/monitoring/hapus/(:num)'] = 'Traffic/Monitoring/hapus/$1';

$route['api/auth/register'] = 'Api/Auth/register';
$route['api/auth/login'] = 'Api/Auth/login';
$route['api/auth/me'] = 'Api/Auth/me';
$route['api/monitoring/stats'] = 'Api/Monitoring/stats';
$route['api/monitoring/(:num)'] = 'Api/Monitoring/handle/$1';
$route['api/monitoring'] = 'Api/Monitoring/handle';
""",
)

draw_code_image(
    "09_status_logic.png",
    "Logika Status Kondisi Sampah",
    """
private function tentukan_status($volume)
{
    if ($volume > 80) {
        return 'Overflow';
    }

    if ($volume > 40) {
        return 'Penuh';
    }

    return 'Kosong';
}
""",
)

draw_code_image(
    "10_model_query.png",
    "Model Query dan Filter User Login",
    """
public function get_all()
{
    $user_id = $this->session->userdata('user_id');
    if ($user_id) {
        $this->db->where('user_id', $user_id);
    }
    $this->db->order_by('waktu_monitoring', 'DESC');
    return $this->db->get($this->table)->result();
}

public function get_stats()
{
    $user_id = $this->session->userdata('user_id');
    $this->db->where('user_id', $user_id);
    $total = $this->db->count_all_results($this->table);
    // Hitung status Kosong, Penuh, dan Overflow milik user aktif.
}
""",
)

draw_code_image(
    "11_api_response.png",
    "Contoh Pengujian RESTful API",
    """
GET http://localhost/smartwaste_monitor/api/monitoring/stats
Authorization: Bearer <token_login>

{
  "status": true,
  "message": "Statistik monitoring berhasil diambil.",
  "data": {
    "total": 2,
    "kosong": 1,
    "penuh": 1,
    "overflow": 0
  }
}
""",
)

draw_code_image(
    "12_react_fetch.png",
    "Integrasi React JS dengan Fetch API",
    """
async function apiFetch(path, options = {}, authToken = token) {
    const headers = options.headers || {};
    if (authToken) {
        headers.Authorization = `Bearer ${authToken}`;
    }

    const response = await fetch(`${API_BASE}${path}`, { ...options, headers });
    const data = await response.json();
    if (!response.ok || data.status === false) {
        throw new Error(data.message || "Request API gagal.");
    }
    return data;
}
""",
)

draw_code_image(
    "13_sql_schema.png",
    "Struktur Database MySQL",
    """
CREATE DATABASE IF NOT EXISTS `smartwaste_monitor`;
USE `smartwaste_monitor`;

CREATE TABLE `users` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nama` varchar(100) NOT NULL,
  `email` varchar(100) NOT NULL UNIQUE,
  `password` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
);

CREATE TABLE `monitoring` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `user_id` int(11) NOT NULL,
  `lokasi_tempat_sampah` varchar(150) NOT NULL,
  `waktu_monitoring` datetime NOT NULL,
  `volume_sampah` int(11) NOT NULL,
  `status_kondisi` enum('Kosong','Penuh','Overflow') NOT NULL,
  `deskripsi` text,
  `foto_bukti` varchar(255) NOT NULL,
  PRIMARY KEY (`id`)
);
""",
)
