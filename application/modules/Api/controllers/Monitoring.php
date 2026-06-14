<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Monitoring extends MX_Controller {

    public function __construct()
    {
        parent::__construct();
        $this->load->model('Monitoring_model');
        $this->load->library('jwt');
        $this->load->helper(['url', 'form']);
    }

    public function handle($id = null)
    {
        $user = $this->authenticated_user();
        if (!$user) {
            return;
        }

        $method = strtoupper($_SERVER['REQUEST_METHOD']);

        if ($method === 'GET' && $id === null) {
            $this->json(true, 'Data monitoring berhasil diambil.', $this->Monitoring_model->get_all($user->id));
            return;
        }

        if ($method === 'GET' && $id !== null) {
            $record = $this->Monitoring_model->get_by_id($id, $user->id);
            if (!$record) {
                $this->json(false, 'Data tidak ditemukan.', null, 404);
                return;
            }
            $this->json(true, 'Detail monitoring berhasil diambil.', $record);
            return;
        }

        if ($method === 'POST' && $id === null) {
            $this->store($user->id);
            return;
        }

        if (($method === 'PUT' || $method === 'PATCH') && $id !== null) {
            $this->update($id, $user->id);
            return;
        }

        if ($method === 'DELETE' && $id !== null) {
            $this->destroy($id, $user->id);
            return;
        }

        $this->json(false, 'Metode request tidak didukung.', null, 405);
    }

    public function stats()
    {
        $user = $this->authenticated_user();
        if (!$user) {
            return;
        }

        $this->json(true, 'Statistik monitoring berhasil diambil.', $this->Monitoring_model->get_stats($user->id));
    }

    private function store($user_id)
    {
        $input = $this->read_input();
        $data = $this->validated_payload($input, $user_id);

        if (!$data) {
            return;
        }

        if (!$this->upload_foto($data, true)) {
            return;
        }

        $id = $this->Monitoring_model->insert($data);
        $record = $this->Monitoring_model->get_by_id($id, $user_id);
        $this->json(true, 'Data monitoring sampah berhasil ditambahkan.', $record, 201);
    }

    private function update($id, $user_id)
    {
        $record = $this->Monitoring_model->get_by_id($id, $user_id);
        if (!$record) {
            $this->json(false, 'Data tidak ditemukan.', null, 404);
            return;
        }

        $input = $this->read_input();
        $data = $this->validated_payload($input, $user_id, false);

        if (!$data) {
            return;
        }

        if (!empty($_FILES['foto_bukti']['name'])) {
            if (!$this->upload_foto($data, false)) {
                return;
            }

            $old_file = FCPATH . 'uploads/' . $record->foto_bukti;
            if (!empty($record->foto_bukti) && file_exists($old_file) && is_file($old_file)) {
                unlink($old_file);
            }
        }

        $this->Monitoring_model->update($id, $user_id, $data);
        $this->json(true, 'Data monitoring sampah berhasil diperbarui.', $this->Monitoring_model->get_by_id($id, $user_id));
    }

    private function destroy($id, $user_id)
    {
        $record = $this->Monitoring_model->get_by_id($id, $user_id);
        if (!$record) {
            $this->json(false, 'Data tidak ditemukan.', null, 404);
            return;
        }

        $file_path = FCPATH . 'uploads/' . $record->foto_bukti;
        if (!empty($record->foto_bukti) && file_exists($file_path) && is_file($file_path)) {
            unlink($file_path);
        }

        $this->Monitoring_model->delete($id, $user_id);
        $this->json(true, 'Data monitoring sampah berhasil dihapus.');
    }

    private function authenticated_user()
    {
        $token = $this->jwt->get_token_from_request();
        if (!$token) {
            $this->json(false, 'Token tidak ditemukan.', null, 401);
            return false;
        }

        $decoded = $this->jwt->verify($token);
        if (!$decoded || empty($decoded->id)) {
            $this->json(false, 'Token tidak valid atau sudah kedaluwarsa.', null, 401);
            return false;
        }

        return $decoded;
    }

    private function read_input()
    {
        if (!empty($_POST)) {
            return $_POST;
        }

        $raw = file_get_contents('php://input');
        $json = json_decode($raw, true);
        return is_array($json) ? $json : [];
    }

    private function validated_payload($input, $user_id, $include_user = true)
    {
        $lokasi = isset($input['lokasi_tempat_sampah']) ? trim($input['lokasi_tempat_sampah']) : '';
        $waktu = isset($input['waktu_monitoring']) ? $input['waktu_monitoring'] : '';
        $volume = isset($input['volume_sampah']) ? (int)$input['volume_sampah'] : -1;
        $deskripsi = isset($input['deskripsi']) ? trim($input['deskripsi']) : '';

        if ($lokasi === '' || $waktu === '') {
            $this->json(false, 'Lokasi tempat sampah dan waktu monitoring wajib diisi.', null, 400);
            return false;
        }

        if ($volume < 0 || $volume > 100) {
            $this->json(false, 'Volume sampah harus berada pada rentang 0 sampai 100 persen.', null, 400);
            return false;
        }

        $data = [
            'lokasi_tempat_sampah' => htmlspecialchars($lokasi),
            'waktu_monitoring' => $waktu,
            'volume_sampah' => $volume,
            'status_kondisi' => $this->tentukan_status($volume),
            'deskripsi' => htmlspecialchars($deskripsi)
        ];

        if ($include_user) {
            $data['user_id'] = $user_id;
        }

        return $data;
    }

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

    private function upload_foto(&$data, $required)
    {
        if (empty($_FILES['foto_bukti']['name'])) {
            if ($required) {
                $this->json(false, 'Foto bukti kondisi TPS wajib diunggah.', null, 400);
                return false;
            }
            return true;
        }

        $config['upload_path'] = './uploads/';
        $config['allowed_types'] = 'jpg|jpeg|png';
        $config['max_size'] = 2048;
        $config['file_name'] = 'waste_' . time() . '_' . uniqid();

        if (!is_dir($config['upload_path'])) {
            mkdir($config['upload_path'], 0755, true);
        }

        $this->load->library('upload');
        $this->upload->initialize($config);

        if (!$this->upload->do_upload('foto_bukti')) {
            $this->json(false, 'Gagal upload foto: ' . $this->upload->display_errors('', ''), null, 400);
            return false;
        }

        $data['foto_bukti'] = $this->upload->data('file_name');
        return true;
    }

    private function json($status, $message, $data = null, $code = 200)
    {
        http_response_code($code);
        header('Content-Type: application/json; charset=utf-8');
        echo json_encode([
            'status' => $status,
            'message' => $message,
            'data' => $data
        ], JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE);
        exit;
    }
}
