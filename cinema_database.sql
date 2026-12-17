-- =====================================
-- DATABASE : CINECLUB
-- =====================================
DROP TABLE IF EXISTS remboursement;
DROP TABLE IF EXISTS paiement;
DROP TABLE IF EXISTS ticket;
DROP TABLE IF EXISTS client;
DROP TABLE IF EXISTS seance;
DROP TABLE IF EXISTS film;
DROP TABLE IF EXISTS siege;
DROP TABLE IF EXISTS salle;
DROP TABLE IF EXISTS tarif;
DROP TABLE IF EXISTS genre;
-- 1. GENRE
CREATE TABLE genre (
    id_genre SERIAL PRIMARY KEY,
    libelle VARCHAR(50) NOT NULL UNIQUE
);

-- 2. SALLE
CREATE TABLE salle (
    id_salle SERIAL PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    capacite INT NOT NULL CHECK (capacite > 0),
    type VARCHAR(30)
);

-- 3. SIEGE
CREATE TABLE siege (
    id_siege SERIAL PRIMARY KEY,
    id_salle INT NOT NULL REFERENCES salle(id_salle),
    rangee VARCHAR(5) NOT NULL,
    numero INT NOT NULL,
    type VARCHAR(30),
    UNIQUE (id_salle, rangee, numero)
);

-- 4. FILM
CREATE TABLE film (
    id_film SERIAL PRIMARY KEY,
    titre VARCHAR(150) NOT NULL,
    duree INT NOT NULL CHECK (duree > 0),
    annee INT,
    realisateur VARCHAR(100),
    synopsis TEXT,
    age_min INT DEFAULT 0,
    id_genre INT REFERENCES genre(id_genre)
);

-- 5. SEANCE
CREATE TABLE seance (
    id_seance SERIAL PRIMARY KEY,
    id_film INT NOT NULL REFERENCES film(id_film),
    id_salle INT NOT NULL REFERENCES salle(id_salle),
    date_heure TIMESTAMP NOT NULL,
    langue VARCHAR(30),
    statut VARCHAR(20) DEFAULT 'programmee'
);

-- 6. CLIENT
CREATE TABLE client (
    id_client SERIAL PRIMARY KEY,
    nom VARCHAR(50) NOT NULL,
    prenom VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    mot_de_passe_hash TEXT NOT NULL,
    telephone VARCHAR(20),
    date_inscription TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 7. TARIF
CREATE TABLE tarif (
    id_tarif SERIAL PRIMARY KEY,
    libelle VARCHAR(50) NOT NULL,
    prix NUMERIC(8,2) NOT NULL CHECK (prix >= 0)
);

-- 8. TICKET
CREATE TABLE ticket (
    id_ticket SERIAL PRIMARY KEY,
    id_seance INT NOT NULL REFERENCES seance(id_seance),
    id_siege INT NOT NULL REFERENCES siege(id_siege),
    id_client INT NOT NULL REFERENCES client(id_client),
    id_tarif INT NOT NULL REFERENCES tarif(id_tarif),
    statut VARCHAR(20) DEFAULT 'en_attente',
    date_reservation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    date_expiration TIMESTAMP
);

-- Prevent double booking
CREATE UNIQUE INDEX unique_ticket_actif
ON ticket(id_seance, id_siege)
WHERE statut IN ('en_attente', 'valide');

-- 9. PAIEMENT
CREATE TABLE paiement (
    id_paiement SERIAL PRIMARY KEY,
    id_ticket INT NOT NULL UNIQUE REFERENCES ticket(id_ticket),
    montant NUMERIC(8,2) NOT NULL CHECK (montant >= 0),
    mode_paiement VARCHAR(30),
    date_paiement TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    statut VARCHAR(20) DEFAULT 'effectue'
);

-- 10. REMBOURSEMENT
CREATE TABLE remboursement (
    id_remboursement SERIAL PRIMARY KEY,
    id_ticket INT NOT NULL UNIQUE REFERENCES ticket(id_ticket),
    montant NUMERIC(8,2) NOT NULL CHECK (montant >= 0),
    date_remboursement TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    motif TEXT
);

-- ==========================================
-- CINEMA DATABASE - CINEWORLD CASABLANCA
-- COMPLETE INSERT SCRIPT
-- ==========================================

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


-- 2. CINEMA ROOMS
INSERT INTO salle (nom, capacite, type) VALUES
('Salle 1 - IMAX', 150, 'IMAX'),
('Salle 2 - Gold', 80, 'VIP'),
('Salle 3 - Classic', 100, 'Standard'),
('Salle 4 - Family', 60, 'Standard');


-- 3. SEATS
-- Automatically generate seats for each room

INSERT INTO siege (id_salle, rangee, numero, type)
SELECT
    s.id_salle,
    CHR(65 + ((n - 1) / config.seats_per_row)::INT),
    ((n - 1) % config.seats_per_row) + 1,
    CASE
        WHEN s.type = 'VIP' THEN 'VIP'
        ELSE 'Standard'
    END
FROM salle s
JOIN (
    VALUES
    (1, 15),
    (2, 10),
    (3, 10),
    (4, 10)
) AS config(id_salle, seats_per_row)
ON s.id_salle = config.id_salle
CROSS JOIN LATERAL
GENERATE_SERIES(1, s.capacite) AS n;


-- 4. REAL MOVIES
INSERT INTO film
(titre, duree, annee, realisateur, synopsis, age_min, id_genre)
VALUES

('Inception', 148, 2010, 'Christopher Nolan',
'A thief enters peoples dreams to steal secrets.', 13, 5),

('Titanic', 195, 1997, 'James Cameron',
'A love story aboard the famous Titanic ship.', 13, 6),

('Interstellar', 169, 2014, 'Christopher Nolan',
'A team travels through space to find a new home for humanity.', 10, 5),

('The Dark Knight', 152, 2008, 'Christopher Nolan',
'Batman fights the Joker to protect Gotham City.', 13, 1),

('Coco', 105, 2017, 'Lee Unkrich',
'A young boy discovers the world of his ancestors.', 0, 7),

('Joker', 122, 2019, 'Todd Phillips',
'The story of Arthur Fleck and his transformation.', 17, 3),

('Parasite', 132, 2019, 'Bong Joon-ho',
'A poor family becomes involved with a wealthy family.', 17, 8),

('Avatar', 162, 2009, 'James Cameron',
'A human explores the extraordinary world of Pandora.', 13, 5);


-- 5. SCREENING SESSIONS
INSERT INTO seance
(id_film, id_salle, date_heure, langue, statut)
VALUES

(1, 1, '2026-12-05 14:00:00', 'Francais', 'programmee'),
(2, 2, '2026-12-05 17:00:00', 'Francais', 'programmee'),
(3, 1, '2026-12-05 20:00:00', 'Anglais', 'programmee'),
(4, 3, '2026-12-06 15:00:00', 'Francais', 'programmee'),
(5, 4, '2026-12-06 11:00:00', 'Francais', 'programmee'),
(6, 2, '2026-12-06 20:00:00', 'Anglais', 'programmee'),
(7, 3, '2026-12-07 18:00:00', 'Francais', 'programmee'),
(8, 1, '2026-12-07 21:00:00', 'Francais', 'programmee');


-- 6. CLIENTS
INSERT INTO client
(nom, prenom, email, mot_de_passe_hash, telephone)
VALUES

('Alaoui', 'Yasmine', 'yasmine@gmail.com',
'demo_hash_001', '0612345678'),

('Benali', 'Adam', 'adam@gmail.com',
'demo_hash_002', '0623456789'),

('El Amrani', 'Sara', 'sara@gmail.com',
'demo_hash_003', '0634567890'),

('Tazi', 'Mehdi', 'mehdi@gmail.com',
'demo_hash_004', '0645678901'),

('Bennani', 'Salma', 'salma@gmail.com',
'demo_hash_005', '0656789012'),

('Fassi', 'Omar', 'omar@gmail.com',
'demo_hash_006', '0667890123');


-- 7. TICKET PRICES
INSERT INTO tarif (libelle, prix) VALUES
('Tarif normal', 20.00),
('Tarif etudiant', 15.00),
('Tarif enfant', 12.00);


-- 8. TICKETS / RESERVATIONS
INSERT INTO ticket
(id_seance, id_siege, id_client, id_tarif,
 statut, date_reservation, date_expiration)
VALUES

-- Ticket 1: Valid
(1, (SELECT id_siege FROM siege
     WHERE id_salle = 1 AND rangee = 'A' AND numero = 1),
 1, 1, 'valide', '2026-12-02 09:00:00', NULL),

-- Ticket 2: Valid
(2, (SELECT id_siege FROM siege
     WHERE id_salle = 2 AND rangee = 'A' AND numero = 2),
 2, 2, 'valide', '2026-12-02 09:10:00', NULL),

-- Ticket 3: Valid
(3, (SELECT id_siege FROM siege
     WHERE id_salle = 1 AND rangee = 'A' AND numero = 3),
 3, 1, 'valide', '2026-12-02 09:20:00', NULL),

-- Ticket 4: Valid
(4, (SELECT id_siege FROM siege
     WHERE id_salle = 3 AND rangee = 'A' AND numero = 1),
 4, 1, 'valide', '2026-12-02 09:30:00', NULL),

-- Ticket 5: Valid
(5, (SELECT id_siege FROM siege
     WHERE id_salle = 4 AND rangee = 'A' AND numero = 1),
 5, 3, 'valide', '2026-12-02 09:40:00', NULL),

-- Ticket 6: Refunded
(6, (SELECT id_siege FROM siege
     WHERE id_salle = 2 AND rangee = 'A' AND numero = 3),
 6, 1, 'rembourse', '2026-12-02 09:45:00', NULL),

-- Ticket 7: Waiting for payment
(7, (SELECT id_siege FROM siege
     WHERE id_salle = 3 AND rangee = 'A' AND numero = 2),
 1, 2, 'en_attente',
 CURRENT_TIMESTAMP,
 CURRENT_TIMESTAMP + INTERVAL '10 minutes');


-- 9. PAYMENTS
INSERT INTO paiement
(id_ticket, montant, mode_paiement, date_paiement, statut)
VALUES

(1, 20.00, 'Carte bancaire', '2026-12-02 09:02:00', 'effectue'),
(2, 15.00, 'Carte bancaire', '2026-12-02 09:12:00', 'effectue'),
(3, 20.00, 'PayPal', '2026-12-02 09:22:00', 'effectue'),
(4, 20.00, 'Carte bancaire', '2026-12-02 09:32:00', 'effectue'),
(5, 12.00, 'Especes', '2026-12-02 09:42:00', 'effectue'),
(6, 20.00, 'Carte bancaire', '2026-12-02 09:47:00', 'rembourse');


-- 10. REFUNDS
INSERT INTO remboursement
(id_ticket, montant, date_remboursement, motif)
VALUES
(6, 20.00, '2026-12-02 09:50:00',
'Annulation de la reservation par le client');


-- ==========================================
-- END OF INSERT SCRIPT
-- ==========================================
