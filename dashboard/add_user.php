<!-- add_user.php -->
<?php
    error_reporting(~E_WARNING & ~E_NOTICE);
    include 'db_conn.php';

    @$nom = $_POST['nom'];
    @$status = $_POST['status'];
    @$image = $_POST['image'];
    @$valider = $_POST['valider'];
    $message = "";
    @$class_message = "";

    if(isset($valider)){
        $class_message = "error";
        if(empty($nom) || empty($status)){
            $message = "remplire tout les champs";
        }else if($_FILES["image"]["size"]==0){
            $message = "remplire tout les champs";
        }else if( !preg_match("#^[a-zA-ZàâäæçèéêëîïœùüûÀÂÄÆÇÈÉÊËÎÏŒÙÜÛ  \-]+$#",$nom)){
            $message = "nom non valide";
        }else if(!preg_match("#jpe?g|png#",$_FILES["image"]["type"])){
            $message = "image non valide";
        }else{
            $Req = $pdo->prepare("SELECT id FROM logs ORDER BY id DESC limit 1");
            $Req->execute();
            $id = $Req->fetchColumn();

            if($status == "Autorisé"){
                $image_path = $nom.".jpg";
                $image_path_final = "authorized/".$nom.".jpg";
            }else{
                $image_path = "inconnu".$id+1 .".jpg";
                $image_path_final = "intruders/"."inconnu".$id+1 .".jpg";
            }


            $req = $pdo->prepare("INSERT INTO logs (person_name,status,image_path,event_time) VALUES(?,?,?,now())");
            $req->execute(array($nom,$status,$image_path));
            move_uploaded_file($_FILES["image"]["tmp_name"],STORAGE_PATH.$image_path_final);
            $message = "Membre ajouté avec succès!";
            $class_message = "succes";
        }
    }
?>

<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Smart Security - Dashboard</title>
    
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <link rel="stylesheet" href="assets/css/add_user.css">
</head>
<body class="bg-light">

    <?php include 'navbar.php'; ?>

    <div class="container mt-4 d-flex justify-content-between align-items-center">
        <h1>Bienvenue sur l'ajout d'utilisateur</h1>
        <span class="text-muted fs-5">
            <i class="far fa-clock me-2"></i>
            Mise à jour : <strong><?php echo date('H:i:s'); ?></strong>
        </span>
    </div>

<div class="form-container">
    <form name="fo" method="post" action="" enctype="multipart/form-data">
        
        <div class="titre-form">Ajouter un Membre</div>

        <div class="label">Login nom</div>
        <input type="text" name="nom" placeholder="Entrer le nom..." />

        <div class="label">Status</div>
        <select name="status" class="form-select" name="status" >
            <option value="Autorisé" selected>Autorisé</option>
            <option value="Non Autorisé">Non Autorisé</option>
        </select>

        <div class="label">Image</div>
        <input type="file" accept="image/*" name="image" class="input-file" />

        <div class="label">&nbsp;</div>
        <input type="submit" name="valider" value="S'inscrire" />
        
    </form> 
</div>
    <div class="<?= $class_message ?>"><?=$message?></div>   



    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>