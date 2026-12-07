<!-- db_conn.php -->
<?php
    // Les variables d'environnement (Mzyan nkhdmou bihom f Docker)
    $host = 'db';  // <-- AHAM TAGHYIR: Mab9ach localhost, wella smito "db"
    $db   = 'security_system';
    $user = 'root';
    $pass = 'rootpassword'; // <-- Nafss l-password li f docker-compose.yml
    $charset = 'utf8mb4';

    $dsn = "mysql:host=$host;dbname=$db;charset=$charset";
    $options = [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
        PDO::ATTR_EMULATE_PREPARES   => false,
    ];

    try {
        $pdo = new PDO($dsn, $user, $pass, $options);
        // echo "Connected successfully"; // Hiyd commentaire ila bghiti t-testi
    } catch (\PDOException $e) {
        // Hna kanchoufo l-error ila ma bghach y-connecté
        throw new \PDOException($e->getMessage(), (int)$e->getCode());
    }

    // Hada code bach y3ref rassou fin kayn
if (file_exists(__DIR__ . '/../storage')) {
    // Ila l9a storage lor (ya3ni rak f XAMPP/Local)
    define('STORAGE_PATH', '../storage/');
} else {
    // Ila mal9ahch lor (ya3ni rak f Docker ola storage dakhl m3ak)
    define('STORAGE_PATH', 'storage/');
}
?>