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
            $this->session->set_flashdata('error', 'Anda harus masuk terlebih dahulu.');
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
            $lokasi = trim($this->input->post('lokasi_tempat_sampah'));
            $waktu = $this->input->post('waktu_monitoring');
            $volume = (int)$this->input->post('volume_sampah');
            $deskripsi = trim($this->input->post('deskripsi'));

            if (empty($lokasi) || empty($waktu)) {
                $this->session->set_flashdata('error', 'Lokasi tempat sampah dan waktu monitoring wajib diisi.');
                redirect('traffic/monitoring/tambah');
            }

            if ($volume < 0 || $volume > 100) {
                $this->session->set_flashdata('error', 'Volume sampah harus berada pada rentang 0 sampai 100 persen.');
                redirect('traffic/monitoring/tambah');
            }

            $simpan_data = [
                'user_id' => $this->session->userdata('user_id'),
                'lokasi_tempat_sampah' => htmlspecialchars($lokasi),
                'waktu_monitoring' => $waktu,
                'volume_sampah' => $volume,
                'status_kondisi' => $this->tentukan_status($volume),
                'deskripsi' => htmlspecialchars($deskripsi)
            ];

            if (!$this->upload_foto($simpan_data)) {
                redirect('traffic/monitoring/tambah');
            }

            $this->Monitoring_model->insert($simpan_data);
            $this->session->set_flashdata('sukses', 'Data monitoring sampah berhasil ditambahkan.');
            redirect('traffic/monitoring');
        }

        $this->load->view('monitoring/form');
    }

    public function edit($id)
    {
        $record = $this->Monitoring_model->get_by_id($id);
        if (!$record || $record->user_id != $this->session->userdata('user_id')) {
            $this->session->set_flashdata('error', 'Data tidak ditemukan atau Anda tidak memiliki akses.');
            redirect('traffic/monitoring');
        }

        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            $lokasi = trim($this->input->post('lokasi_tempat_sampah'));
            $waktu = $this->input->post('waktu_monitoring');
            $volume = (int)$this->input->post('volume_sampah');
            $deskripsi = trim($this->input->post('deskripsi'));

            if (empty($lokasi) || empty($waktu)) {
                $this->session->set_flashdata('error', 'Lokasi tempat sampah dan waktu monitoring wajib diisi.');
                redirect('traffic/monitoring/edit/' . $id);
            }

            if ($volume < 0 || $volume > 100) {
                $this->session->set_flashdata('error', 'Volume sampah harus berada pada rentang 0 sampai 100 persen.');
                redirect('traffic/monitoring/edit/' . $id);
            }

            $update_data = [
                'lokasi_tempat_sampah' => htmlspecialchars($lokasi),
                'waktu_monitoring' => $waktu,
                'volume_sampah' => $volume,
                'status_kondisi' => $this->tentukan_status($volume),
                'deskripsi' => htmlspecialchars($deskripsi)
            ];

            if (!empty($_FILES['foto_bukti']['name'])) {
                if (!$this->upload_foto($update_data)) {
                    redirect('traffic/monitoring/edit/' . $id);
                }

                $old_file = FCPATH . 'uploads/' . $record->foto_bukti;
                if (!empty($record->foto_bukti) && file_exists($old_file) && is_file($old_file)) {
                    unlink($old_file);
                }
            }

            $this->Monitoring_model->update($id, $update_data);
            $this->session->set_flashdata('sukses', 'Data monitoring sampah berhasil diperbarui.');
            redirect('traffic/monitoring');
        }

        $data['record'] = $record;
        $this->load->view('monitoring/form', $data);
    }

    public function hapus($id)
    {
        $record = $this->Monitoring_model->get_by_id($id);
        if (!$record || $record->user_id != $this->session->userdata('user_id')) {
            $this->session->set_flashdata('error', 'Data tidak ditemukan atau Anda tidak memiliki akses.');
            redirect('traffic/monitoring');
        }

        $file_path = FCPATH . 'uploads/' . $record->foto_bukti;
        if (!empty($record->foto_bukti) && file_exists($file_path) && is_file($file_path)) {
            unlink($file_path);
        }

        $this->Monitoring_model->delete($id);
        $this->session->set_flashdata('sukses', 'Data monitoring sampah berhasil dihapus.');
        redirect('traffic/monitoring');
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

    private function upload_foto(&$data)
    {
        if (empty($_FILES['foto_bukti']['name'])) {
            $this->session->set_flashdata('error', 'Foto bukti kondisi TPS wajib diunggah.');
            return false;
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
            $this->session->set_flashdata('error', 'Gagal upload foto: ' . $this->upload->display_errors('', ''));
            return false;
        }

        $data['foto_bukti'] = $this->upload->data('file_name');
        return true;
    }
}
