USE oryon_db;

-- ==========================================
-- INSERT UTILISATEURS
-- ==========================================
INSERT INTO Utilisateur (nom, prenom, email, motDePasse, role, actif) VALUES
('Martin', 'Luc', 'luc@mail.com', '$2b$12$SqheqZ2BiOJ2A0Pzr2GlWORBsm8HIBgAUn5EOjjm.h8WKz4FRCFRu', 'acheteur', TRUE),/*123456*/
('Durand', 'Emma', 'emma@mail.com', '$2b$12$LTuMNhTfJ877Z05.yFKQuukZ3ci4juNGURtkn76UcRjHHdtojnZ9.', 'vendeur', TRUE),/*abcdef*/
('Dupont', 'Julie', 'julie@mail.com', '$2b$12$cJKPbrAGm6r4TDewml6m9uPNqjCjGaLx/vXhoSXvC4LbCFctPDjKO', 'vendeur', TRUE), /*uvwxyz*/
('Moreau', 'Antoine', 'antoine@mail.com', '$2b$12$Erv4TCgMUKdsw2eVzlPhGelN.YEZPcrqYlMpSxMlgal.t/4YKuJGe', 'acheteur', TRUE),/*000000*/
('Admin', 'Système', 'admin@oryon.com', '$2b$12$48XjqgLaigA6xM4WvtjkSeM7fvLOR6BdWbiPOJ6VGQ/Ga9GW/cAKG', 'admin', TRUE); /*adminpass*/

-- ==========================================
-- INSERT ARTICLES
-- ==========================================
INSERT INTO Article (titre, description, categorie, prix, disponible, stock, id_utilisateur) VALUES
-- Électronique
('Casque Bluetooth JBL Tune 510BT', 'Casque sans fil en bon état, autonomie 40h', 'Électronique', 35.00, TRUE, 5, 2),
('Clé USB 64Go SanDisk', 'Clé USB utilisée pour les cours, formatée et prête à l’usage', 'Électronique', 10.00, TRUE, 15, 1),
('Souris Logitech M185', 'Souris sans fil compacte, parfaite pour un ordinateur portable', 'Électronique', 12.00, TRUE, 8, 3),

-- Livres usagés
('Mathématiques pour ingénieurs', 'Livre universitaire usagé, quelques surlignages', 'Livre', 18.00, TRUE, 12, 1),
('Psychologie générale – 3e édition', 'Livre en bon état, idéal pour cours de psycho 101', 'Livre', 14.00, TRUE, 6, 2),
('Introduction au SQL', 'Livre usagé, parfait pour apprendre les bases des bases de données', 'Livre', 9.50, TRUE, 7, 3),

-- Accessoires
('Sac à dos Herschel', 'Sac à dos noir, parfait pour transporter un laptop', 'Accessoire', 25.00, TRUE, 4, 2),
('Calculatrice scientifique Casio FX-300MS', 'Fonctionne très bien, idéale pour examens', 'Accessoire', 15.00, TRUE, 10, 1),
('Gourde thermos 500ml', 'Garde au froid 12h, parfaite pour les cours', 'Accessoire', 8.00, TRUE, 20, 3),
('Organiseur de bureau', 'Petit range-stylos et accessoires, comme neuf', 'Accessoire', 6.00, TRUE, 10, 1);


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
