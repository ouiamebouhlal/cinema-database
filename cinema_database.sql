
-- =====================================
-- DATABASE : CINECLUB
-- CREATION DES TABLES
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
    date_seance DATE NOT NULL,
    heure_seance TIME NOT NULL,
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
    date_inscription DATE DEFAULT CURRENT_DATE,
    role VARCHAR(20) DEFAULT 'client'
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
    date_reservation DATE DEFAULT CURRENT_DATE,
    date_expiration DATE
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
    date_paiement DATE DEFAULT CURRENT_DATE,
    statut VARCHAR(20) DEFAULT 'effectue'
);

-- 10. REMBOURSEMENT
CREATE TABLE remboursement (
    id_remboursement SERIAL PRIMARY KEY,
    id_ticket INT NOT NULL UNIQUE REFERENCES ticket(id_ticket),
    montant NUMERIC(8,2) NOT NULL CHECK (montant >= 0),
    date_remboursement DATE DEFAULT CURRENT_DATE,
    motif VARCHAR(200)
);

-- =====================================
-- DATABASE : CINECLUB
-- INSERTION DES DONNEES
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
INSERT INTO siege (id_salle, rangee, numero, type)
SELECT
    s.id_salle,
    CHR(65 + ((g.n - 1) / 10)::INT),
    ((g.n - 1) % 10) + 1,
    CASE
        WHEN s.type = 'VIP' THEN 'VIP'
        ELSE 'Standard'
    END
FROM salle s
JOIN LATERAL GENERATE_SERIES(1, s.capacite) AS g(n)
ON TRUE;

-- 4. FILMS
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

-- 5. SEANCES
INSERT INTO seance
(id_film, id_salle, date_seance, heure_seance, langue, statut)
VALUES
(1, 1, '2026-12-20', '14:00', 'Francais', 'programmee'),
(2, 2, '2026-12-20', '17:00', 'Francais', 'programmee'),
(3, 1, '2026-12-20', '20:00', 'Anglais', 'programmee'),
(4, 3, '2026-12-21', '15:00', 'Francais', 'programmee'),
(5, 4, '2026-12-21', '11:00', 'Francais', 'programmee'),
(6, 2, '2026-12-21', '20:00', 'Anglais', 'programmee'),
(7, 3, '2026-12-22', '18:00', 'Francais', 'programmee'),
(8, 1, '2026-12-22', '21:00', 'Francais', 'programmee');

-- 6. TARIFS
INSERT INTO tarif (libelle, prix) VALUES
('Tarif normal', 20.00),
('Tarif etudiant', 15.00),
('Tarif enfant', 12.00);

-- =====================================
-- CLIENTS, TICKETS, PAIEMENTS AND
-- REMBOURSEMENTS ARE EMPTY INITIALLY.
-- Clients will register through Streamlit.
-- =====================================
