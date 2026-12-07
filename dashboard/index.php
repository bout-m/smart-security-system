<?php
    error_reporting(~E_WARNING & ~E_NOTICE);
    include 'db_conn.php';
    @$nbr_Alerts_total;
    @$nbr_Alerts_Ahd;
    $req=$pdo->prepare("SELECT COUNT(*) FROM logs");
    $req->execute();
    $nbr_Alerts_total = $req->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE()");
    $req2->execute();
    $nbr_Alerts_Ahd = $req2->fetchColumn();
    
    $day1 = date('l', strtotime('-6 day'));
    $day2 = date('l', strtotime('-5 day'));
    $day3 = date('l', strtotime('-4 day'));
    $day4 = date('l', strtotime('-3 day'));
    $day5 = date('l', strtotime('-2 day'));
    $day6 = date('l', strtotime('-1 day'));
    $day7 = date('l');

    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE() - INTERVAL 6 DAY");
    $req2->execute();
    $nbr_Alerts_day1 = $req2->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE() - INTERVAL 5 DAY");
    $req2->execute();
    $nbr_Alerts_day2 = $req2->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE() - INTERVAL 4 DAY");
    $req2->execute();
    $nbr_Alerts_day3 = $req2->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE() - INTERVAL 3 DAY");
    $req2->execute();
    $nbr_Alerts_day4 = $req2->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE() - INTERVAL 2 DAY");
    $req2->execute();
    $nbr_Alerts_day5 = $req2->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE() - INTERVAL 1 DAY");
    $req2->execute();
    $nbr_Alerts_day6 = $req2->fetchColumn();
    $req2=$pdo->prepare("SELECT COUNT(*) FROM logs WHERE DATE(event_time) = CURDATE()");
    $req2->execute();
    $nbr_Alerts_day7 = $req2->fetchColumn();
    
    $req3 = $pdo->prepare("SELECT image_path,status FROM logs ORDER BY event_time DESC LIMIT 1");
    $req3->setFetchMode(PDO::FETCH_ASSOC);
    $req3->execute();
    $tab = $req3->fetchAll();

    // Hna zedna Verification bach ila kant tab khawya may-3tikch error
    if(count($tab) > 0) {
        if($tab[0]['status'] == "Autorisé"){
            $image_path = "authorized/".$tab[0]['image_path'];
        }else{
            $image_path = "intruders/".$tab[0]['image_path'];
        }
    } else {
        $image_path = "placeholder.jpg"; // Taswira par defaut ila makan walo
    }

    $REQ = $pdo->prepare("SELECT status FROM system_state");
    $REQ->execute();
    $etat_system = $REQ->fetchColumn();
?>

<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Security - Dashboard</title>
    
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    
    <link rel="stylesheet" href="assets/css/style.css"> 
</head>
<body class="bg-light">

    <?php include 'navbar.php'; ?>

    <div class="container mt-4 d-flex justify-content-between align-items-center">
        <h1>Bienvenue sur le Dashboard</h1>
        <span class="text-muted fs-5">
            <i class="far fa-clock me-2"></i>
            Mise à jour : <strong><?php echo date('H:i:s'); ?></strong>
        </span>
    </div>

    <div class="column">
        <div class="card">
            <div class="card-body">
                <h5 class="card-title"><i class="fas fa-bell me-2"></i>Alertes Aujourd'hui</h5>
                <p class="card-text">
                    Nombre d'alertes:<?= $nbr_Alerts_Ahd ?>
                </p>            
            </div>
        </div>
        
        <div class="card">
            <div class="card-body">
                <h5 class="card-title"><i class="fas fa-eye me-2"></i>Détections totales</h5>
                <p class="card-text">
                    Nombre d'alertes:<?= $nbr_Alerts_total ?>
                </p>
            </div>
        </div>
        
        <div class="card">
            <div class="card-body">
                <h5 class="card-title"><i class="fas fa-server me-2"></i>État du système</h5>
                <?php if($etat_system == "Inactive") {?>
                    <p class="card-text">Inactive 🛑</p>
                <?php } else {?>
                    <p class="card-text">Active 🟢</p>
                <?php } ?>
            </div>
        </div>
    </div>

    <div class="column">
        <div class="card_">
            <div class="card-header bg-white">
                <h5 class="mb-0"><i class="fas fa-chart-line me-2 text-primary"></i>Statistiques de la semaine</h5>
            </div>
            <div class="card-body">
                <canvas id="weeklyChart" style="max-height: 400px;"></canvas>
            </div>
        </div>

        <div class="card_">
            <div class="image">
                <img src="<?= STORAGE_PATH . $image_path ?>" alt="Security Camera" class="img-fluid">
            </div>
        </div>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script>
        const ctx = document.getElementById('weeklyChart');
        new Chart(ctx, {
            type: 'line', 
            data: {
            labels: [
                "<?= $day1 ?>", "<?= $day2 ?>", "<?= $day3 ?>", 
                "<?= $day4 ?>", "<?= $day5 ?>", "<?= $day6 ?>", "<?= $day7 ?>"
            ],
            datasets: [{
                    label: 'Nombre d\'alertes',
                    data: [
                        <?= $nbr_Alerts_day1 ?>, <?= $nbr_Alerts_day2 ?>, 
                        <?= $nbr_Alerts_day3 ?>, <?= $nbr_Alerts_day4 ?>, 
                        <?= $nbr_Alerts_day5 ?>, <?= $nbr_Alerts_day6 ?>, 
                        <?= $nbr_Alerts_day7 ?>
                    ],
                    borderWidth: 3,
                    borderColor: '#0d6efd',
                    backgroundColor: 'rgba(13, 110, 253, 0.1)',
                    fill: true, 
                    tension: 0.4 
                }]
            },
            options: {
                responsive: true,
                scales: {
                    y: { beginAtZero: true }
                }
            }
        });
    </script>
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>