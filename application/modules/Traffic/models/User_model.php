<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class User_model extends CI_Model {

    private $table = 'users';

    public function __construct()
    {
        parent::__construct();
        $this->load->database();
    }

    public function get_by_id($id)
    {
        return $this->db->get_where($this->table, ['id' => $id])->row();
    }

    public function get_by_email($email)
    {
        return $this->db->get_where($this->table, ['email' => $email])->row();
    }

    public function create($data)
    {
        // Map name ke nama agar cocok dengan skema database users asli Anda
        if (isset($data['name'])) {
            $data['nama'] = $data['name'];
            unset($data['name']);
        }
        $this->db->insert($this->table, $data);
        return $this->db->insert_id();
    }
}
