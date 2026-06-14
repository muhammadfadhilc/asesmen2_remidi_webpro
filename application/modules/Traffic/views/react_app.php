<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>React Frontend - SmartWaste Monitor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        body { background: #f4f7f2; color: #172119; }
        .navbar { background: #1f5a35; }
        .panel { border: 0; border-radius: 8px; box-shadow: 0 10px 24px rgba(31, 90, 53, .08); }
        .photo { width: 96px; height: 64px; object-fit: cover; border-radius: 6px; }
        .status-pill { border-radius: 999px; padding: .35rem .7rem; font-size: .8rem; font-weight: 700; }
        .status-Kosong { background: #198754; color: #fff; }
        .status-Penuh { background: #ffc107; color: #2f2600; }
        .status-Overflow { background: #dc3545; color: #fff; }
    </style>
</head>
<body>
<nav class="navbar navbar-expand-lg navbar-dark py-3">
    <div class="container">
        <a class="navbar-brand fw-bold" href="<?= site_url('traffic/dashboard'); ?>">SmartWaste Monitor</a>
        <div class="d-flex gap-2">
            <a href="<?= site_url('traffic/dashboard'); ?>" class="btn btn-sm btn-light">Dashboard PHP</a>
            <a href="<?= site_url('traffic/monitoring'); ?>" class="btn btn-sm btn-outline-light">CRUD PHP</a>
        </div>
    </div>
</nav>

<main id="root" class="container py-5"></main>

<script src="https://cdn.jsdelivr.net/npm/react@18/umd/react.development.js"></script>
<script src="https://cdn.jsdelivr.net/npm/react-dom@18/umd/react-dom.development.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@babel/standalone/babel.min.js"></script>
<script type="text/babel">
const API_BASE = "<?= site_url('api'); ?>";
const UPLOAD_BASE = "<?= base_url('uploads/'); ?>";

function App() {
    const [token, setToken] = React.useState(localStorage.getItem("smartwaste_token") || "");
    const [mode, setMode] = React.useState("login");
    const [message, setMessage] = React.useState("");
    const [records, setRecords] = React.useState([]);
    const [stats, setStats] = React.useState(null);
    const [form, setForm] = React.useState({
        lokasi_tempat_sampah: "",
        waktu_monitoring: new Date().toISOString().slice(0, 16),
        volume_sampah: 0,
        deskripsi: "",
        foto_bukti: null
    });

    React.useEffect(() => {
        if (token) {
            loadData(token);
        }
    }, [token]);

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

    async function loadData(authToken = token) {
        try {
            const [listResponse, statsResponse] = await Promise.all([
                apiFetch("/monitoring", {}, authToken),
                apiFetch("/monitoring/stats", {}, authToken)
            ]);
            setRecords(listResponse.data || []);
            setStats(statsResponse.data || null);
        } catch (error) {
            setMessage(error.message);
        }
    }

    async function handleAuth(event) {
        event.preventDefault();
        setMessage("");
        const data = Object.fromEntries(new FormData(event.currentTarget).entries());
        try {
            const endpoint = mode === "register" ? "/auth/register" : "/auth/login";
            const response = await apiFetch(endpoint, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify(data)
            }, "");
            localStorage.setItem("smartwaste_token", response.access_token);
            setToken(response.access_token);
            setMessage(mode === "register" ? "Registrasi berhasil dan login otomatis." : "Login berhasil.");
        } catch (error) {
            setMessage(error.message);
        }
    }

    async function handleCreate(event) {
        event.preventDefault();
        setMessage("");
        const payload = new FormData();
        payload.append("lokasi_tempat_sampah", form.lokasi_tempat_sampah);
        payload.append("waktu_monitoring", form.waktu_monitoring.replace("T", " ") + ":00");
        payload.append("volume_sampah", form.volume_sampah);
        payload.append("deskripsi", form.deskripsi);
        if (form.foto_bukti) {
            payload.append("foto_bukti", form.foto_bukti);
        }

        try {
            await apiFetch("/monitoring", { method: "POST", body: payload });
            setForm({
                lokasi_tempat_sampah: "",
                waktu_monitoring: new Date().toISOString().slice(0, 16),
                volume_sampah: 0,
                deskripsi: "",
                foto_bukti: null
            });
            event.currentTarget.reset();
            setMessage("Data monitoring berhasil ditambahkan lewat React.");
            loadData();
        } catch (error) {
            setMessage(error.message);
        }
    }

    async function handleEdit(record) {
        const lokasi = prompt("Lokasi tempat sampah:", record.lokasi_tempat_sampah);
        if (lokasi === null) return;
        const volume = prompt("Volume sampah 0-100:", record.volume_sampah);
        if (volume === null) return;
        const deskripsi = prompt("Deskripsi:", record.deskripsi || "");
        if (deskripsi === null) return;

        try {
            await apiFetch(`/monitoring/${record.id}`, {
                method: "PUT",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    lokasi_tempat_sampah: lokasi,
                    waktu_monitoring: record.waktu_monitoring,
                    volume_sampah: volume,
                    deskripsi
                })
            });
            setMessage("Data monitoring berhasil diperbarui lewat React.");
            loadData();
        } catch (error) {
            setMessage(error.message);
        }
    }

    async function handleDelete(record) {
        if (!confirm(`Hapus data ${record.lokasi_tempat_sampah}?`)) return;
        try {
            await apiFetch(`/monitoring/${record.id}`, { method: "DELETE" });
            setMessage("Data monitoring berhasil dihapus lewat React.");
            loadData();
        } catch (error) {
            setMessage(error.message);
        }
    }

    function logout() {
        localStorage.removeItem("smartwaste_token");
        setToken("");
        setRecords([]);
        setStats(null);
        setMessage("Logout frontend React berhasil.");
    }

    if (!token) {
        return (
            <div className="row justify-content-center">
                <div className="col-lg-5">
                    <div className="card panel p-4">
                        <h3 className="fw-bold text-success mb-1">Frontend React</h3>
                        <p className="text-secondary small">Login atau registrasi untuk menguji RESTful API SmartWaste.</p>
                        {message && <div className="alert alert-info border-0 small">{message}</div>}
                        <form onSubmit={handleAuth}>
                            {mode === "register" && (
                                <div className="mb-3">
                                    <label className="form-label fw-semibold">Nama</label>
                                    <input name="name" className="form-control" required />
                                </div>
                            )}
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Email</label>
                                <input name="email" type="email" className="form-control" defaultValue={mode === "login" ? "operator@smartwaste.com" : ""} required />
                            </div>
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Password</label>
                                <input name="password" type="password" className="form-control" defaultValue={mode === "login" ? "password123" : ""} minLength="6" required />
                            </div>
                            <button className="btn btn-success w-100" type="submit">{mode === "login" ? "Login API" : "Register API"}</button>
                        </form>
                        <button className="btn btn-link mt-3" onClick={() => setMode(mode === "login" ? "register" : "login")}>
                            {mode === "login" ? "Belum punya akun? Register" : "Sudah punya akun? Login"}
                        </button>
                    </div>
                </div>
            </div>
        );
    }

    return (
        <div>
            <div className="d-flex flex-wrap align-items-center justify-content-between gap-3 mb-4">
                <div>
                    <h3 className="fw-bold mb-1">Frontend React SmartWaste</h3>
                    <p className="text-secondary mb-0">Data diambil langsung dari RESTful API menggunakan fetch.</p>
                </div>
                <button className="btn btn-outline-danger" onClick={logout}>Logout React</button>
            </div>

            {message && <div className="alert alert-info border-0">{message}</div>}

            <div className="row g-3 mb-4">
                <Stat label="Total" value={stats?.total ?? 0} color="dark" />
                <Stat label="Kosong" value={stats?.kosong ?? 0} color="success" />
                <Stat label="Penuh" value={stats?.penuh ?? 0} color="warning" />
                <Stat label="Overflow" value={stats?.overflow ?? 0} color="danger" />
            </div>

            <div className="row g-4">
                <div className="col-lg-4">
                    <div className="card panel p-4">
                        <h5 className="fw-bold mb-3">Tambah Monitoring</h5>
                        <form onSubmit={handleCreate}>
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Lokasi</label>
                                <input className="form-control" value={form.lokasi_tempat_sampah} onChange={e => setForm({ ...form, lokasi_tempat_sampah: e.target.value })} required />
                            </div>
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Waktu</label>
                                <input type="datetime-local" className="form-control" value={form.waktu_monitoring} onChange={e => setForm({ ...form, waktu_monitoring: e.target.value })} required />
                            </div>
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Volume (%)</label>
                                <input type="number" min="0" max="100" className="form-control" value={form.volume_sampah} onChange={e => setForm({ ...form, volume_sampah: e.target.value })} required />
                            </div>
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Deskripsi</label>
                                <textarea className="form-control" rows="3" value={form.deskripsi} onChange={e => setForm({ ...form, deskripsi: e.target.value })}></textarea>
                            </div>
                            <div className="mb-3">
                                <label className="form-label fw-semibold">Foto Bukti</label>
                                <input type="file" accept="image/png,image/jpeg" className="form-control" onChange={e => setForm({ ...form, foto_bukti: e.target.files[0] })} required />
                            </div>
                            <button className="btn btn-success w-100">Simpan via API</button>
                        </form>
                    </div>
                </div>

                <div className="col-lg-8">
                    <div className="card panel p-4">
                        <div className="d-flex justify-content-between align-items-center mb-3">
                            <h5 className="fw-bold mb-0">Data Monitoring dari API</h5>
                            <button className="btn btn-sm btn-outline-success" onClick={() => loadData()}>Refresh</button>
                        </div>
                        <div className="table-responsive">
                            <table className="table align-middle">
                                <thead className="table-light">
                                    <tr>
                                        <th>Foto</th>
                                        <th>Lokasi</th>
                                        <th>Volume</th>
                                        <th>Status</th>
                                        <th>Aksi</th>
                                    </tr>
                                </thead>
                                <tbody>
                                    {records.length === 0 && (
                                        <tr><td colSpan="5" className="text-center text-muted py-4">Belum ada data.</td></tr>
                                    )}
                                    {records.map(record => (
                                        <tr key={record.id}>
                                            <td>
                                                {record.foto_bukti ? (
                                                    <a href={`${UPLOAD_BASE}${record.foto_bukti}`} target="_blank">
                                                        <img className="photo" src={`${UPLOAD_BASE}${record.foto_bukti}`} alt="Foto bukti" />
                                                    </a>
                                                ) : "-"}
                                            </td>
                                            <td>
                                                <strong>{record.lokasi_tempat_sampah}</strong>
                                                <div className="small text-muted">{record.waktu_monitoring}</div>
                                                <div className="small">{record.deskripsi || "-"}</div>
                                            </td>
                                            <td>{record.volume_sampah}%</td>
                                            <td><span className={`status-pill status-${record.status_kondisi}`}>{record.status_kondisi}</span></td>
                                            <td className="text-nowrap">
                                                <button className="btn btn-sm btn-outline-warning me-1" onClick={() => handleEdit(record)}>Edit</button>
                                                <button className="btn btn-sm btn-outline-danger" onClick={() => handleDelete(record)}>Hapus</button>
                                            </td>
                                        </tr>
                                    ))}
                                </tbody>
                            </table>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}

function Stat({ label, value, color }) {
    return (
        <div className="col-md-3">
            <div className={`card panel p-3 bg-${color} ${color === "warning" ? "text-dark" : "text-white"}`}>
                <small className="fw-bold text-uppercase">{label}</small>
                <h2 className="fw-bold mt-2 mb-0">{value}</h2>
            </div>
        </div>
    );
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />);
</script>
</body>
</html>
