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
    id_genre INT REFERENCES genre(id_genre),
    poster_url TEXT                          -- FIX: was missing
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
    date_expiration TIMESTAMP                -- FIX: was DATE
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
-- 1. GENRES
INSERT INTO genre (libelle) VALUES
('Action'), ('Comedie'), ('Drame'), ('Horreur'),
('Science-fiction'), ('Romance'), ('Animation'), ('Thriller');

-- 2. SALLES
INSERT INTO salle (nom, capacite, type) VALUES
('Salle 1 - IMAX', 150, 'IMAX'),
('Salle 2 - Gold', 80, 'VIP'),
('Salle 3 - Classic', 100, 'Standard'),
('Salle 4 - Family', 60, 'Standard');

-- 3. SIEGES (created automatically, rows of 10)
INSERT INTO siege (id_salle, rangee, numero, type)
SELECT
    s.id_salle,
    CHR(65 + ((g.n - 1) / 10)::INT),
    ((g.n - 1) % 10) + 1,
    CASE WHEN s.type = 'VIP' THEN 'VIP' ELSE 'Standard' END
FROM salle s
JOIN LATERAL GENERATE_SERIES(1, s.capacite) AS g(n) ON TRUE;

-- 4. TARIFS
INSERT INTO tarif (libelle, prix) VALUES
('Tarif normal', 20.00),
('Tarif etudiant', 15.00),
('Tarif enfant', 12.00);
