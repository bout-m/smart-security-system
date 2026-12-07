<!-- navbar.php -->
<?php
$current_page = basename($_SERVER['PHP_SELF']);
?>

<nav class="navbar navbar-expand-lg navbar-dark bg-dark shadow-sm">
  <div class="container">
    <a class="navbar-brand fw-bold" href="index.php">
      <i class="fas fa-user-shield me-2"></i>Smart Guard
    </a>

    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav">
      <span class="navbar-toggler-icon"></span>
    </button>

    <div class="collapse navbar-collapse" id="navbarNav">
      <ul class="navbar-nav ms-auto">
        
        <li class="nav-item">
          <a class="nav-link <?php echo ($current_page == 'index.php') ? 'active' : ''; ?>" href="index.php">
            <i class="fas fa-chart-line me-1"></i> Dashboard
          </a>
        </li>

        <li class="nav-item">
          <a class="nav-link <?php echo ($current_page == 'history.php') ? 'active' : ''; ?>" href="history.php">
            <i class="fas fa-history me-1"></i> Historique
          </a>
        </li>

        <li class="nav-item">
          <a class="nav-link <?php echo ($current_page == 'add_user.php') ? 'active' : ''; ?>" href="add_user.php">
            <i class="fas fa-user-plus me-1"></i> Ajouter Personne
          </a>
        </li>

      </ul>
    </div>
  </div>
</nav>