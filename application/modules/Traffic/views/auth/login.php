<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login - SmartWaste Monitor</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <!-- Font Inter dari Google Fonts -->
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {
            font-family: 'Inter', sans-serif;
            background-color: #0b0f19;
            color: #f1f5f9;
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            overflow: hidden;
            position: relative;
        }
        /* Efek Glow di Background */
        .glow-1 {
            position: absolute;
            top: 15%;
            left: 15%;
            width: 350px;
            height: 350px;
            background: rgba(79, 70, 229, 0.15);
            border-radius: 50%;
            filter: blur(100px);
            z-index: -1;
        }
        .glow-2 {
            position: absolute;
            bottom: 15%;
            right: 15%;
            width: 350px;
            height: 350px;
            background: rgba(147, 51, 234, 0.12);
            border-radius: 50%;
            filter: blur(100px);
            z-index: -1;
        }
        .login-card {
            background: rgba(30, 41, 59, 0.45);
            backdrop-filter: blur(16px);
            -webkit-backdrop-filter: blur(16px);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 20px;
            padding: 2.5rem;
            width: 100%;
            max-width: 440px;
            box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.3), 0 10px 10px -5px rgba(0, 0, 0, 0.2);
        }
        .logo-box {
            width: 50px;
            height: 50px;
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1.5rem;
            box-shadow: 0 8px 16px rgba(79, 70, 229, 0.3);
        }
        .form-control {
            background-color: #090d16;
            border: 1px solid #334155;
            color: #f1f5f9;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            transition: all 0.2s ease;
        }
        .form-control:focus {
            background-color: #090d16;
            border-color: #6366f1;
            color: #f1f5f9;
            box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2);
        }
        .btn-submit {
            background: linear-gradient(135deg, #4f46e5 0%, #6366f1 100%);
            border: none;
            color: white;
            padding: 0.75rem;
            border-radius: 10px;
            font-weight: 600;
            transition: all 0.2s ease;
        }
        .btn-submit:hover {
            transform: translateY(-1px);
            box-shadow: 0 10px 15px -3px rgba(79, 70, 229, 0.3);
        }
        .text-link {
            color: #818cf8;
            text-decoration: none;
            font-weight: 600;
        }
        .text-link:hover {
            color: #a5b4fc;
        }
    </style>
</head>
<body>

    <div class="glow-1"></div>
    <div class="glow-2"></div>

    <div class="login-card text-center">
        <!-- Logo -->
        <div class="logo-box">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="text-white"><path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"></path><circle cx="12" cy="13" r="4"></circle></svg>
        </div>
        
        <h3 class="fw-bold mb-1">SmartWaste Monitor</h3>
        <p class="text-secondary small mb-4">Masuk untuk memantau kondisi tempat sampah kota</p>

        <!-- Flashdata Alert -->
        <?php if(isset($_SESSION['error'])): ?>
            <div class="alert alert-danger border-0 bg-danger bg-opacity-10 text-danger text-start small mb-3">
                <?= $_SESSION['error']; ?>
            </div>
            <?php unset($_SESSION['error']); ?>
        <?php endif; ?>
        <?php if(isset($_SESSION['sukses'])): ?>
            <div class="alert alert-success border-0 bg-success bg-opacity-10 text-success text-start small mb-3">
                <?= $_SESSION['sukses']; ?>
            </div>
            <?php unset($_SESSION['sukses']); ?>
        <?php endif; ?>

        <!-- Form Login -->
        <form action="<?= site_url('traffic/auth/login'); ?>" method="POST" class="text-start">
            <div class="mb-3">
                <label class="form-label text-slate-300 small fw-medium">Email Operator</label>
                <input type="email" name="email" class="form-control" placeholder="operator@smartwaste.com" required autocomplete="off">
            </div>

            <div class="mb-4">
                <label class="form-label text-slate-300 small fw-medium">Password</label>
                <input type="password" name="password" class="form-control" placeholder="••••••••" required>
            </div>

            <button type="submit" class="btn btn-submit w-100 mb-3">Masuk</button>
        </form>

        <p class="text-secondary small mb-0">Belum punya akun? <a href="<?= site_url('traffic/auth/register'); ?>" class="text-link">Daftar Operator</a></p>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
