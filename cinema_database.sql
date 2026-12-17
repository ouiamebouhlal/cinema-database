-- =====================================
-- INSERT DATA : CINECLUB
-- =====================================

-- 1. GENRES
INSERT INTO genre (libelle) VALUES
('Action'),
('Comedie'),
('Drame'),
('Horreur'),
('Science-fiction'),
('Romance'),
('Animation'),
('Thriller');


-- 2. SALLES
INSERT INTO salle (nom, capacite, type) VALUES
('Salle 1 - IMAX', 150, 'IMAX'),
('Salle 2 - Gold', 80, 'VIP'),
('Salle 3 - Classic', 100, 'Standard'),
('Salle 4 - Family', 60, 'Standard');


-- 3. SIEGES
INSERT INTO siege (id_salle, rangee, numero, type) VALUES
(1, 'A', 1, 'Standard'),
(1, 'A', 2, 'Standard'),
(1, 'A', 3, 'Standard'),
(1, 'A', 4, 'Standard'),
(2, 'A', 1, 'VIP'),
(2, 'A', 2, 'VIP'),
(2, 'A', 3, 'VIP'),
(2, 'A', 4, 'VIP'),
(3, 'A', 1, 'Standard'),
(3, 'A', 2, 'Standard'),
(3, 'A', 3, 'Standard'),
(4, 'A', 1, 'Standard'),
(4, 'A', 2, 'Standard');


-- 4. FILMS
INSERT INTO film (titre, duree, annee, realisateur, synopsis, age_min, id_genre) VALUES
('Inception', 148, 2010, 'Christopher Nolan', 'A thief enters peoples dreams to steal secrets.', 13, 5),
('Titanic', 195, 1997, 'James Cameron', 'A love story aboard the famous Titanic ship.', 13, 6),
('Interstellar', 169, 2014, 'Christopher Nolan', 'A team travels through space to find a new home for humanity.', 10, 5),
('The Dark Knight', 152, 2008, 'Christopher Nolan', 'Batman fights the Joker to protect Gotham City.', 13, 1),
('Coco', 105, 2017, 'Lee Unkrich', 'A young boy discovers the world of his ancestors.', 0, 7),
('Joker', 122, 2019, 'Todd Phillips', 'The story of Arthur Fleck and his transformation.', 17, 3),
('Parasite', 132, 2019, 'Bong Joon-ho', 'A poor family becomes involved with a wealthy family.', 17, 8),
('Avatar', 162, 2009, 'James Cameron', 'A human explores the extraordinary world of Pandora.', 13, 5);


-- 5. SEANCES
INSERT INTO seance (id_film, id_salle, date_seance, heure_seance, langue, statut) VALUES
(1, 1, '2026-12-05', '14:00:00', 'Francais', 'programmee'),
(2, 2, '2026-12-05', '17:00:00', 'Francais', 'programmee'),
(3, 1, '2026-12-05', '20:00:00', 'Anglais', 'programmee'),
(4, 3, '2026-12-06', '15:00:00', 'Francais', 'programmee'),
(5, 4, '2026-12-06', '11:00:00', 'Francais', 'programmee'),
(6, 2, '2026-12-06', '20:00:00', 'Anglais', 'programmee'),
(7, 3, '2026-12-07', '18:00:00', 'Francais', 'programmee'),
(8, 1, '2026-12-07', '21:00:00', 'Francais', 'programmee');


-- 6. CLIENTS
INSERT INTO client (nom, prenom, email, mot_de_passe, telephone, date_inscription) VALUES
('Alaoui', 'Yasmine', 'yasmine@gmail.com', 'demo123', '0612345678', '2026-12-01'),
('Benali', 'Adam', 'adam@gmail.com', 'demo123', '0623456789', '2026-12-01'),
('El Amrani', 'Sara', 'sara@gmail.com', 'demo123', '0634567890', '2026-12-01'),
('Tazi', 'Mehdi', 'mehdi@gmail.com', 'demo123', '0645678901', '2026-12-01'),
('Bennani', 'Salma', 'salma@gmail.com', 'demo123', '0656789012', '2026-12-01'),
('Fassi', 'Omar', 'omar@gmail.com', 'demo123', '0667890123', '2026-12-01');


-- 7. TARIFS
INSERT INTO tarif (libelle, prix) VALUES
('Tarif normal', 20.00),
('Tarif etudiant', 15.00),
('Tarif enfant', 12.00);


-- 8. TICKETS
INSERT INTO ticket (id_seance, id_siege, id_client, id_tarif, statut, date_reservation) VALUES
(1, 1, 1, 1, 'valide', '2026-12-02'),
(2, 6, 2, 2, 'valide', '2026-12-02'),
(3, 2, 3, 1, 'valide', '2026-12-02'),
(4, 9, 4, 1, 'valide', '2026-12-02'),
(5, 12, 5, 3, 'valide', '2026-12-02'),
(6, 7, 6, 1, 'rembourse', '2026-12-02'),
(7, 10, 1, 2, 'en_attente', '2026-12-02');


-- 9. PAIEMENTS
INSERT INTO paiement (id_ticket, montant, mode_paiement, date_paiement, statut) VALUES
(1, 20.00, 'Carte bancaire', '2026-12-02', 'effectue'),
(2, 15.00, 'Carte bancaire', '2026-12-02', 'effectue'),
(3, 20.00, 'PayPal', '2026-12-02', 'effectue'),
(4, 20.00, 'Carte bancaire', '2026-12-02', 'effectue'),
(5, 12.00, 'Especes', '2026-12-02', 'effectue'),
(6, 20.00, 'Carte bancaire', '2026-12-02', 'rembourse');


-- 10. REMBOURSEMENTS
INSERT INTO remboursement (id_ticket, montant, date_remboursement, motif) VALUES
(6, 20.00, '2026-12-02', 'Annulation de la reservation par le client');


-- =====================================
-- END OF DATA
-- =====================================
