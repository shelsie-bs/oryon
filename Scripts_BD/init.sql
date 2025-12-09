DROP DATABASE IF EXISTS oryon_db;

CREATE DATABASE oryon_db
   DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci;

USE oryon_db;

-- ==========================================
-- TABLE UTILISATEUR
-- ==========================================
DROP TABLE IF EXISTS Utilisateur;

CREATE TABLE Utilisateur (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL,
    motDePasse VARCHAR(255) NOT NULL,
    role ENUM('acheteur', 'vendeur', 'admin') NOT NULL DEFAULT 'acheteur',
    actif BOOLEAN DEFAULT TRUE
);

-- ==========================================
-- TABLE ARTICLE
-- ==========================================
DROP TABLE IF EXISTS Article;

CREATE TABLE Article (
    id INT AUTO_INCREMENT PRIMARY KEY,
    titre VARCHAR(150) NOT NULL,
    description TEXT,
    categorie VARCHAR(100),
    prix DECIMAL(10,2) NOT NULL CHECK (prix >= 0),
    disponible BOOLEAN DEFAULT TRUE,
    stock INT DEFAULT 0,
    id_utilisateur INT NULL,
    FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE SET NULL
);

-- ==========================================
-- TABLE VENTE
-- ==========================================
DROP TABLE IF EXISTS Vente;

CREATE TABLE Vente (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_utilisateur INT NULL,
    prixTotal DECIMAL(10,2) NOT NULL CHECK (prixTotal >= 0),
    date_vente DATE NOT NULL,
    status ENUM('en_attente', 'payée', 'annulée', 'terminée') DEFAULT 'en_attente',
    FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE SET NULL
);

-- ==========================================
-- TABLE LIGNEVENTE (association entre Vente et Article)
-- ==========================================
DROP TABLE IF EXISTS LigneVente;

CREATE TABLE LigneVente (
    id_Vente INT NOT NULL,
    id_Article INT NOT NULL,
    quantite INT NOT NULL CHECK (quantite > 0),
    PRIMARY KEY (id_Vente, id_Article),
    FOREIGN KEY (id_Vente) REFERENCES Vente(id)
        ON DELETE CASCADE,
    FOREIGN KEY (id_Article) REFERENCES Article(id)
        ON DELETE CASCADE
);

-- ==========================================
-- TABLE RESERVATION
-- ==========================================
DROP TABLE IF EXISTS Reservation;

CREATE TABLE Reservation (
    id INT AUTO_INCREMENT PRIMARY KEY,
    id_utilisateur INT NULL,
    date_reservation DATE NOT NULL,
    date_limite DATE NOT NULL,
    status ENUM('en_cours', 'expirée', 'annulée') DEFAULT 'en_cours',
    FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE SET NULL
);

-- ==========================================
-- TABLE RESERVATION_ARTICLE (association entre Réservation et Article)
-- ==========================================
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

DROP TABLE IF EXISTS Token;

CREATE TABLE Token (
    id INT AUTO_INCREMENT PRIMARY KEY,
    refresh_token VARCHAR(512) NOT NULL UNIQUE,
    is_revoked BOOLEAN DEFAULT FALSE,
    id_utilisateur INT NOT NULL,

    CONSTRAINT fk_utilisateur
        FOREIGN KEY (id_utilisateur) REFERENCES Utilisateur(id)
        ON DELETE CASCADE
);
CREATE INDEX idx_user_id ON Token (id_utilisateur);