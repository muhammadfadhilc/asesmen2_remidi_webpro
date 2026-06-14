<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Auth extends MX_Controller {

    public function __construct()
    {
        parent::__construct();
        $this->load->model('User_model');
        $this->load->library('session');
        $this->load->helper(['url', 'form']);
    }

    public function register()
    {
        // Jika user sudah login, arahkan ke dashboard
        if ($this->session->userdata('user_id')) {
            redirect('traffic/dashboard');
        }

        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            $name = $this->input->post('name');
            $email = $this->input->post('email');
            $password = $this->input->post('password');

            if (empty($name) || empty($email) || empty($password)) {
                $this->session->set_flashdata('error', 'Semua kolom wajib diisi.');
                redirect('traffic/auth/register');
            }

            if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
                $this->session->set_flashdata('error', 'Format email tidak valid.');
                redirect('traffic/auth/register');
            }

            if (strlen($password) < 6) {
                $this->session->set_flashdata('error', 'Password minimal 6 karakter.');
                redirect('traffic/auth/register');
            }

            // Cek apakah email sudah terdaftar
            $exists = $this->User_model->get_by_email($email);
            if ($exists) {
                $this->session->set_flashdata('error', 'Email sudah terdaftar.');
                redirect('traffic/auth/register');
            }

            $user_data = [
                'name' => htmlspecialchars($name),
                'email' => strtolower($email),
                'password' => password_hash($password, PASSWORD_BCRYPT)
            ];

            $this->User_model->create($user_data);
            $this->session->set_flashdata('sukses', 'Pendaftaran berhasil! Silakan login.');
            redirect('traffic/auth/login');
        }

        $this->load->view('auth/register');
    }

    public function login()
    {
        // Jika user sudah login, arahkan ke dashboard
        if ($this->session->userdata('user_id')) {
            redirect('traffic/dashboard');
        }

        if ($_SERVER['REQUEST_METHOD'] === 'POST') {
            $email = $this->input->post('email');
            $password = $this->input->post('password');

            if (empty($email) || empty($password)) {
                $this->session->set_flashdata('error', 'Email dan password wajib diisi.');
                redirect('traffic/auth/login');
            }

            if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
                $this->session->set_flashdata('error', 'Format email tidak valid.');
                redirect('traffic/auth/login');
            }

            $user = $this->User_model->get_by_email(strtolower($email));

            if (!$user || !password_verify($password, $user->password)) {
                $this->session->set_flashdata('error', 'Email atau password salah.');
                redirect('traffic/auth/login');
            }

            // Simpan data ke session
            $session_data = [
                'user_id' => $user->id,
                'user_name' => $user->nama, // kolom database 'nama'
                'user_email' => $user->email
            ];
            $this->session->set_userdata($session_data);

            redirect('traffic/dashboard');
        }

        $this->load->view('auth/login');
    }

    public function logout()
    {
        $this->session->sess_destroy();
        redirect('traffic/auth/login');
    }
}
