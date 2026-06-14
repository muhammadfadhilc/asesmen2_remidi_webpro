<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Dashboard extends MX_Controller {

    public function __construct()
    {
        parent::__construct();
        $this->load->model('Monitoring_model');
        $this->load->library('session');
        $this->load->helper(['url']);

        // Proteksi Halaman: Wajib login
        if (!$this->session->userdata('user_id')) {
            $this->session->set_flashdata('error', 'Anda harus masuk terlebih dahulu.');
            redirect('traffic/auth/login');
        }
    }

    public function index()
    {
        // Ambil data statistik kemacetan
        $data['stats'] = $this->Monitoring_model->get_stats();
        
        // Ambil 5 data telemetri terbaru
        $data['records'] = $this->Monitoring_model->get_all();
        
        $this->load->view('dashboard', $data);
    }
}
