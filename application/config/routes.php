<?php
defined('BASEPATH') OR exit('No direct script access allowed');

/*
| -------------------------------------------------------------------------
| URI ROUTING
| -------------------------------------------------------------------------
*/

// Rute Default: Arahkan ke Dashboard Tampilan Klasik
$route['default_controller'] = 'Traffic/Dashboard';
$route['404_override'] = '';
$route['translate_uri_dashes'] = FALSE;

// ==========================================
// 1. RUTE WEB KLASIK (Tampilan HTML / Session)
// ==========================================
$route['traffic'] = 'Traffic/Dashboard';
$route['react'] = 'Traffic/React/index';
$route['traffic/dashboard'] = 'Traffic/Dashboard/index';
$route['traffic/auth/login'] = 'Traffic/Auth/login';
$route['traffic/auth/register'] = 'Traffic/Auth/register';
$route['traffic/auth/logout'] = 'Traffic/Auth/logout';

$route['traffic/monitoring'] = 'Traffic/Monitoring/index';
$route['traffic/monitoring/tambah'] = 'Traffic/Monitoring/tambah';
$route['traffic/monitoring/edit/(:num)'] = 'Traffic/Monitoring/edit/$1';
$route['traffic/monitoring/hapus/(:num)'] = 'Traffic/Monitoring/hapus/$1';

// ==========================================
// 2. RUTE RESTful API (JSON / JWT / Postman)
// ==========================================
$route['api/auth/register'] = 'Api/Auth/register';
$route['api/auth/login'] = 'Api/Auth/login';
$route['api/auth/logout'] = 'Api/Auth/logout';
$route['api/auth/me'] = 'Api/Auth/me';

$route['api/monitoring/stats'] = 'Api/Monitoring/stats';
$route['api/monitoring/(:num)'] = 'Api/Monitoring/handle/$1';
$route['api/monitoring'] = 'Api/Monitoring/handle';

// Rute backup bawaan template
$route['api/post/(:num)'] = 'Api/Post/handle/$1';
$route['api/post'] = 'Api/Post/handle';
