<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Monitoring_model extends CI_Model {

    private $table = 'monitoring';

    public function __construct()
    {
        parent::__construct();
        $this->load->database();
    }

    public function get_all($user_id = null)
    {
        if ($user_id) {
            $this->db->where('user_id', $user_id);
        }
        $this->db->order_by('waktu_monitoring', 'DESC');
        return $this->db->get($this->table)->result();
    }

    public function get_by_id($id, $user_id = null)
    {
        $this->db->where('id', $id);
        if ($user_id) {
            $this->db->where('user_id', $user_id);
        }
        return $this->db->get($this->table)->row();
    }

    public function insert($data)
    {
        $this->db->insert($this->table, $data);
        return $this->db->insert_id();
    }

    public function update($id, $user_id, $data)
    {
        $this->db->where(['id' => $id, 'user_id' => $user_id]);
        return $this->db->update($this->table, $data);
    }

    public function delete($id, $user_id)
    {
        $this->db->where(['id' => $id, 'user_id' => $user_id]);
        return $this->db->delete($this->table);
    }

    public function get_stats($user_id)
    {
        $this->db->where('user_id', $user_id);
        $total = $this->db->count_all_results($this->table);

        $this->db->where(['user_id' => $user_id, 'status_kondisi' => 'Kosong']);
        $kosong = $this->db->count_all_results($this->table);

        $this->db->where(['user_id' => $user_id, 'status_kondisi' => 'Penuh']);
        $penuh = $this->db->count_all_results($this->table);

        $this->db->where(['user_id' => $user_id, 'status_kondisi' => 'Overflow']);
        $overflow = $this->db->count_all_results($this->table);

        return [
            'total' => $total,
            'kosong' => $kosong,
            'penuh' => $penuh,
            'overflow' => $overflow
        ];
    }
}
