USE OryonBD;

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

