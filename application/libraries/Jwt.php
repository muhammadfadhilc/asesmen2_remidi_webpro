<?php
defined('BASEPATH') OR exit('No direct script access allowed');

class Jwt {
    
    private $secret_key = 'YOUR_SECRET_KEY';

    public function create($payload) {
        $header = array('typ' => 'JWT', 'alg' => 'HS256');
        $segments = array();
        $segments[] = $this->urlsafeB64Encode(json_encode($header));
        $segments[] = $this->urlsafeB64Encode(json_encode($payload));
        $signing_input = implode('.', $segments);
        $signature = $this->sign($signing_input, $this->secret_key, 'HS256');
        $segments[] = $this->urlsafeB64Encode($signature);
        return implode('.', $segments);
    }
    
    public function verify($jwt) {
        try {
            return $this->decode($jwt, $this->secret_key, 'HS256');
        } catch (Exception $e) {
            return false;
        }
    }

    public function get_token_from_request() {
        $headers = array();
        if (isset($_SERVER['Authorization'])) {
            $headers = trim($_SERVER["Authorization"]);
        } else if (isset($_SERVER['HTTP_AUTHORIZATION'])) { // Nginx or fast CGI
            $headers = trim($_SERVER["HTTP_AUTHORIZATION"]);
        } elseif (function_exists('apache_request_headers')) {
            $requestHeaders = apache_request_headers();
            $requestHeaders = array_combine(array_map('ucwords', array_keys($requestHeaders)), array_values($requestHeaders));
            if (isset($requestHeaders['Authorization'])) {
                $headers = trim($requestHeaders['Authorization']);
            }
        }
        
        if (!empty($headers)) {
            if (preg_match('/Bearer\s(\S+)/', $headers, $matches)) {
                return $matches[1];
            }
        }

        // Fallback 1: Ambil dari custom header 'token'
        if (isset($_SERVER['HTTP_TOKEN'])) {
            return trim($_SERVER['HTTP_TOKEN']);
        }

        // Fallback 2: Ambil dari query string '?token=...'
        if (isset($_GET['token'])) {
            return trim($_GET['token']);
        }
        
        return false;
    }

    public function encode($payload, $key, $algo = 'HS256') {
        $header = array('typ' => 'JWT', 'alg' => $algo);
        $segments = array();
        $segments[] = $this->urlsafeB64Encode(json_encode($header));
        $segments[] = $this->urlsafeB64Encode(json_encode($payload));
        $signing_input = implode('.', $segments);
        $signature = $this->sign($signing_input, $key, $algo);
        $segments[] = $this->urlsafeB64Encode($signature);
        return implode('.', $segments);
    }
    
    public function decode($jwt, $key, $algo = 'HS256') {
        $tks = explode('.', $jwt);
        if (count($tks) != 3) {
            throw new Exception('Wrong number of segments');
        }
        list($headb64, $bodyb64, $cryptob64) = $tks;
        if (null === ($header = json_decode($this->urlsafeB64Decode($headb64)))) {
            throw new Exception('Invalid header encoding');
        }
        if (null === ($payload = json_decode($this->urlsafeB64Decode($bodyb64)))) {
            throw new Exception('Invalid claims encoding');
        }
        $sig = $this->urlsafeB64Decode($cryptob64);
        $signing_input = $headb64 . '.' . $bodyb64;
        if ($sig != $this->sign($signing_input, $key, $algo)) {
            throw new Exception('Signature verification failed');
        }
        return $payload;
    }
    
    private function sign($msg, $key, $algo = 'HS256') {
        if ($algo == 'HS256') {
            return hash_hmac('sha256', $msg, $key, true);
        }
        throw new Exception("Unsupported algorithm");
    }
    
    private function urlsafeB64Encode($input) {
        return str_replace('=', '', strtr(base64_encode($input), '+/', '-_'));
    }
    
    private function urlsafeB64Decode($input) {
        $remainder = strlen($input) % 4;
        if ($remainder) {
            $padlen = 4 - $remainder;
            $input .= str_repeat('=', $padlen);
        }
        return base64_decode(strtr($input, '-_', '+/'));
    }
}
