<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class React extends MX_Controller {

    public function __construct()
    {
        parent::__construct();
        $this->load->helper(['url']);
    }

    public function index()
    {
        $this->load->view('react_app');
    }
}
