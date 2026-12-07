CREATE DATABASE IF NOT EXISTS security_system;
USE security_system;

CREATE TABLE IF NOT EXISTS logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    person_name VARCHAR(255) NOT NULL,
    status VARCHAR(50) NOT NULL,
    image_path VARCHAR(255) NOT NULL,
    event_time DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS system_state (
    id INT PRIMARY KEY,
    status VARCHAR(50) DEFAULT 'Active',
    last_update DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- N-inseriw l-etat par defaut bach matl9ach error f dashboard
INSERT INTO system_state (id, status) VALUES (1, 'Active') ON DUPLICATE KEY UPDATE id=1;