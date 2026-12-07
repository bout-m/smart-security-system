<!-- history.php -->
<?php
    error_reporting(~E_WARNING & ~E_NOTICE);
    include 'db_conn.php';

    $req = $pdo->prepare("SELECT * FROM logs ORDER BY event_time DESC");
    $req->setFetchMode(PDO::FETCH_ASSOC);
	$req->execute();
	$tab=$req->fetchAll();


?>
<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Security - Dashboard</title>
    
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link rel="stylesheet" href="assets/css/history.css">
</head>
<body class="bg-light">

    <?php include 'navbar.php'; ?>

    <div class="container mt-4 d-flex justify-content-between align-items-center">
        <h1>Bienvenue sur l'historique</h1>
        <span class="text-muted fs-5">
            <i class="far fa-clock me-2"></i>
            Mise à jour : <strong><?php echo date('H:i:s'); ?></strong>
        </span>
    </div>

    <?php 
    for($i=0;$i<count($tab);$i++){ 
        $image_path = $tab[$i]['image_path'];
        $nom = $tab[$i]['person_name'];
        $status = $tab[$i]['status'];
        $time = $tab[$i]['event_time'];
        
        if($status == "Autorisé"){
            $text_color = 'text-success';
           $image_path_final = STORAGE_PATH . "authorized/" . $image_path;
        }else{
            $text_color = 'text-danger';
            $image_path_final = STORAGE_PATH . "intruders/" . $image_path;
        }
    ?>
    <div class="infos">

        <div class="image">
            <img src="<?= $image_path_final ?>" alt="">
        </div>

        <div class="info">
    
            <div class="nom">
                <?=  $nom ?>
            </div>
            <div class="status <?= $text_color ?>">
                <?= $status ?>
            </div>
            <div class="time">
                <?= $time ?>
            </div>

        </div>
    </div>

    <?php } ?>


    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>