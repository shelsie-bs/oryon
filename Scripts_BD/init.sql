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

INSERT INTO Utilisateur (nom, prenom, email, password, role, actif) VALUES
('Martin', 'Luc', 'luc@mail.com', '1234', 'acheteur', TRUE),
('Durand', 'Emma', 'emma@mail.com', 'abcd', 'vendeur', TRUE),
('Dupont', 'Julie', 'julie@mail.com', 'xyz', 'acheteur,vendeur', TRUE),
('Moreau', 'Antoine', 'antoine@mail.com', '0000', 'acheteur', TRUE),
('Admin', 'Système', 'admin@oryon.com', 'adminpass', 'admin', TRUE);

INSERT INTO Article (titre, description, categorie, prix, id_utilisateur) VALUES
('Café Arabica', 'Café 100% arabica de Colombie', 'Boisson', 12.50, 2),
('Thé Vert Bio', 'Thé vert naturel sans additifs', 'Boisson', 9.90, 2),
('Tasse artisanale', 'Tasse faite main en céramique', 'Accessoire', 15.00, 3),
('Chocolat Noir 85%', 'Tablette artisanale équitable', 'Alimentation', 7.80, 3),
('Mug en bambou', 'Écologique et réutilisable', 'Accessoire', 11.50, 2);

INSERT INTO Vente (id_utilisateur, prixTotal, quantite, date_vente) VALUES
(1, 22.40, 2, '2025-09-25'),
(3, 30.00, 3, '2025-09-27'),
(4, 9.90, 1, '2025-09-28');

INSERT INTO LigneVente (id_Vente, id_Article, quantite) VALUES
(1, 1, 1),
(1, 2, 1),
(2, 3, 2),
(2, 4, 1),
(3, 2, 1);

INSERT INTO Reservation (id_utilisateur, date_reservation, date_limite) VALUES
(1, '2025-10-10', '2025-10-13'),
(3, '2025-10-15', '2025-10-18'),
(4, '2025-10-16', '2025-10-19');

INSERT INTO Reservation_Article (id_Reservation, id_Article) VALUES
(1, 5),
(2, 3),
(2, 4),
(3, 1);

