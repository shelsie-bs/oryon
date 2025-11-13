USE oryon_db;

-- ==========================================
-- INSERT UTILISATEURS
-- ==========================================
INSERT INTO Utilisateur (nom, prenom, email, motDePasse, role, actif) VALUES
('Martin', 'Luc', 'luc@mail.com', '123456', 'acheteur', TRUE),
('Durand', 'Emma', 'emma@mail.com', 'abcdef', 'vendeur', TRUE),
('Dupont', 'Julie', 'julie@mail.com', 'uvwxyz', 'vendeur', TRUE), 
('Moreau', 'Antoine', 'antoine@mail.com', '000000', 'acheteur', TRUE),
('Admin', 'Système', 'admin@oryon.com', 'adminpass', 'admin', TRUE);

-- ==========================================
-- INSERT ARTICLES
-- ==========================================
INSERT INTO Article (titre, description, categorie, prix, disponible, stock, id_utilisateur) VALUES
('Café Arabica', 'Café 100% arabica de Colombie', 'Boisson', 12.50, TRUE, 20, 2),
('Thé Vert Bio', 'Thé vert naturel sans additifs', 'Boisson', 9.90, TRUE, 35, 1),
('Tasse artisanale', 'Tasse faite main en céramique', 'Accessoire', 15.00, TRUE, 10, 3),
('Chocolat Noir 85%', 'Tablette artisanale équitable', 'Alimentation', 7.80, TRUE, 25, 3),
('Mug en bambou', 'Écologique et réutilisable', 'Accessoire', 11.50, TRUE, 15, 1);

-- ==========================================
-- INSERT VENTES
-- ==========================================
INSERT INTO Vente (id_utilisateur, prixTotal, date_vente, status) VALUES
(1, 22.40, '2025-09-25', 'payée'),
(3, 30.00, '2025-09-27', 'payée'),
(4, 9.90, '2025-09-28', 'en_attente');

-- ==========================================
-- INSERT LIGNES DE VENTE
-- ==========================================
INSERT INTO LigneVente (id_Vente, id_Article, quantite) VALUES
(1, 1, 1),
(1, 2, 1),
(2, 3, 2),
(2, 4, 1),
(3, 2, 1);

-- ==========================================
-- INSERT RESERVATIONS
-- ==========================================
INSERT INTO Reservation (id_utilisateur, date_reservation, date_limite, status) VALUES
(1, '2025-10-10', '2025-10-13', 'en_cours'),
(3, '2025-10-15', '2025-10-18', 'en_cours'),
(4, '2025-10-16', '2025-10-19', 'en_cours');

-- ==========================================
-- INSERT ASSOCIATIONS RESERVATION_ARTICLE
-- ==========================================
INSERT INTO Reservation_Article (id_Reservation, id_Article) VALUES
(1, 5),
(2, 3),
(2, 4),
(3, 1);
