CREATE DATABASE IF NOT EXISTS hotel_pets CHARACTER SET utf8mb4;
USE hotel_pets;

CREATE TABLE IF NOT EXISTS tutores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    email VARCHAR(100) NOT NULL
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS pets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    especie VARCHAR(50) NOT NULL,
    raca VARCHAR(50),
    idade INT,
    tutor_id INT NOT NULL,
    CONSTRAINT fk_pets_tutor FOREIGN KEY (tutor_id) REFERENCES tutores(id)
        ON DELETE CASCADE
) ENGINE=InnoDB;

INSERT INTO tutores (nome, telefone, email) VALUES 
('Mariana Costa', '(47) 99111-2222', 'mariana@email.com'),
('Lucas Rocha', '(47) 98222-3333', 'lucas@email.com');

INSERT INTO pets (nome, especie, raca, idade, tutor_id) VALUES 
('Mel', 'Cachorro', 'Poodle', 5, 1),
('Luna', 'Gato', 'Persa', 3, 1),
('Bob', 'Cachorro', 'Golden Retriever', 2, 2);