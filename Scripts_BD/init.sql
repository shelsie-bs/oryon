DROP DATABASE IF EXISTS OryonBD;

CREATE DATABASE OryonBD
   DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;

USE OryonBD;

DROP TABLE IF EXISTS Utilisateur;

CREATE TABLE Utilisateur (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role SET('acheteur', 'vendeur', 'admin') NOT NULL DEFAULT 'acheteur',
    actif BOOLEAN DEFAULT TRUE
);

DROP TABLE IF EXISTS Article;

CREATE TABLE Article (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titre VARCHAR(150) NOT NULL,
    description TEXT,
    categorie VARCHAR(100),
    prix DECIMAL(10,2) NOT NULL,
    id_utilisateur INT NULL,
    FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE SET NULL
);

DROP TABLE IF EXISTS Vente;

CREATE TABLE Vente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_utilisateur INT NULL,
    prixTotal DECIMAL(10,2) NOT NULL,
    quantite INT NOT NULL,
    date_vente DATE NOT NULL,
    FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE SET NULL
);

DROP TABLE IF EXISTS LigneVente;

CREATE TABLE LigneVente (
    id_Vente INT NOT NULL,
    id_Article INT NOT NULL,
    quantite INT NOT NULL,
    PRIMARY KEY (id_Vente, id_Article),
    FOREIGN KEY (id_Vente) REFERENCES Vente(id)
        ON DELETE CASCADE,
    FOREIGN KEY (id_Article) REFERENCES Article(id)
        ON DELETE CASCADE
);

DROP TABLE IF EXISTS Reservation;

CREATE TABLE Reservation (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_utilisateur INT NULL,
    date_reservation DATE NOT NULL,
    date_limite DATE NOT NULL,
    FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE SET NULL
);

DROP TABLE IF EXISTS Reservation_Article;

CREATE TABLE Reservation_Article (
    id_Reservation INT NOT NULL,
    id_Article INT NOT NULL,
    PRIMARY KEY (id_Reservation, id_Article),
    FOREIGN KEY (id_Reservation) REFERENCES Reservation(id)
        ON DELETE CASCADE,
    FOREIGN KEY (id_Article) REFERENCES Article(id)
        ON DELETE CASCADE
);

