<<<<<<< HEAD

import streamlit as st
import psycopg2
import hashlib
from datetime import date
import qrcode
from io import BytesIO

st.set_page_config(page_title="CINECLUB", page_icon="🎬")

# DATABASE
conn = psycopg2.connect(
    host="localhost",
    database="cinema",
    user="postgres",
    password="h ouiame b",
    port="5432",
    options="-c client_encoding=UTF8"
)

def read(sql, params=()):
    cur = conn.cursor()
    cur.execute(sql, params)
    data = cur.fetchall()
    cur.close()
    return data

def execute(sql, params=()):
    cur = conn.cursor()
    cur.execute(sql, params)
    conn.commit()
    cur.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
def generate_qr(ticket_id, amount):
    data = f"CINECLUB|Ticket:{ticket_id}|Amount:{amount} DH"

    qr = qrcode.make(data)

    image = BytesIO()
    qr.save(image, format="PNG")
    image.seek(0)

    return image

if "user" not in st.session_state:
    st.session_state.user = None

st.title("🎬 CINECLUB")

# LOGIN / REGISTER
if st.session_state.user is None:

    page = st.radio("", ["Connexion", "Inscription"], horizontal=True)

    if page == "Inscription":
        with st.form("register"):
            nom = st.text_input("Nom")
            prenom = st.text_input("Prénom")
            email = st.text_input("Email")
            telephone = st.text_input("Téléphone")
            password = st.text_input("Mot de passe", type="password")
            submit = st.form_submit_button("S'inscrire")

        if submit:
            if not all([nom, prenom, email, telephone, password]):
                st.error("Remplissez tous les champs.")
            elif read("SELECT id_client FROM client WHERE email=%s", (email,)):
                st.error("Email déjà utilisé.")
            else:
                execute("""
                    INSERT INTO client
                    (nom, prenom, email, telephone, mot_de_passe_hash)
                    VALUES (%s,%s,%s,%s,%s)
                """, (nom, prenom, email, telephone, hash_password(password)))
                st.success("Compte créé ! Connectez-vous.")

    else:
        with st.form("login"):
            email = st.text_input("Email")
            password = st.text_input("Mot de passe", type="password")
            submit = st.form_submit_button("Se connecter")

        if submit:
            user = read("""
                SELECT id_client, nom, prenom, email,
                       mot_de_passe_hash, role
                FROM client WHERE email=%s
            """, (email,))

            if user and user[0][4] == hash_password(password):
                st.session_state.user = user[0]
                st.rerun()
            else:
                st.error("Email ou mot de passe incorrect.")

# CONNECTED SPACE
else:
    user = st.session_state.user
    uid, nom, prenom, email, password, role = user

    st.sidebar.write(f"Bienvenue {prenom}")

    if st.sidebar.button("Déconnexion"):
        st.session_state.user = None
        st.rerun()

    # CLIENT
    if role == "client":
        menu = st.sidebar.radio(
            "Menu",
            ["Films", "Réserver", "Mes tickets", "Mon profil"]
        )

        if menu == "Films":
            films = read("""
                SELECT f.titre, f.duree, f.annee, g.libelle
                FROM film f
                LEFT JOIN genre g ON f.id_genre=g.id_genre
            """)
            st.subheader("Films")
            for f in films:
                st.write(f"🎬 {f[0]} | {f[1]} min | {f[2]} | {f[3]}")

        elif menu == "Réserver":
            seances = read("""
                SELECT se.id_seance, f.titre, se.date_seance,
                       se.heure_seance, sa.nom
                FROM seance se
                JOIN film f ON se.id_film=f.id_film
                JOIN salle sa ON se.id_salle=sa.id_salle
            """)
            tarifs = read("SELECT id_tarif, libelle, prix FROM tarif")

            if seances and tarifs:
                sd = {f"{s[1]} - {s[2]} - {s[3]} - {s[4]}": s[0] for s in seances}
                td = {f"{t[1]} - {t[2]} DH": t[0] for t in tarifs}

                choix = st.selectbox("Séance", list(sd))
                sieges = read("""
                    SELECT si.id_siege, si.rangee, si.numero
                    FROM siege si
                    JOIN seance se ON si.id_salle=se.id_salle
                    WHERE se.id_seance=%s
                    AND NOT EXISTS (
                        SELECT 1 FROM ticket t
                        WHERE t.id_seance=se.id_seance
                        AND t.id_siege=si.id_siege
                        AND t.statut IN ('en_attente','valide')
                    )
                """, (sd[choix],))

                if sieges:
                    seat = {f"{s[1]}-{s[2]}": s[0] for s in sieges}
                    selected_seat = st.selectbox("Siège", list(seat))
                    tariff = st.selectbox("Tarif", list(td))

                    if st.button("Réserver"):
                        try:
                            execute("""
                                INSERT INTO ticket
                                (id_seance,id_siege,id_client,id_tarif,statut)
                                VALUES (%s,%s,%s,%s,'valide')
                            """, (sd[choix], seat[selected_seat], uid, td[tariff]))
                            st.success("Réservation réussie !")
                        except Exception:
                            conn.rollback()
                            st.error("Siège déjà réservé.")
                else:
                    st.warning("Aucun siège disponible.")
            else:
                st.info("Aucune séance ou tarif disponible.")

        
        elif menu == "Mes tickets":
            st.subheader("Mes tickets")

            tickets = read("""
                SELECT t.id_ticket, f.titre, s.date_seance,
                       s.heure_seance, t.statut, ta.prix, p.id_paiement
                FROM ticket t
                JOIN seance s ON t.id_seance = s.id_seance
                JOIN film f ON s.id_film = f.id_film
                JOIN tarif ta ON t.id_tarif = ta.id_tarif
                LEFT JOIN paiement p ON p.id_ticket = t.id_ticket
                WHERE t.id_client = %s
                ORDER BY t.id_ticket DESC
            """, (uid,))

            if not tickets:
                st.info("Vous n'avez aucune réservation.")

            for ticket in tickets:
                st.write(f"**Ticket N° :** {ticket[0]}")
                st.write(f"**Film :** {ticket[1]}")
                st.write(f"**Date :** {ticket[2]}")
                st.write(f"**Heure :** {ticket[3]}")
                st.write(f"**Statut :** {ticket[4]}")
                st.write(f"**Prix :** {ticket[5]} DH")

                if ticket[4] == "valide" and ticket[2] >= date.today():

                    if ticket[6] is None:
                        if st.button("Payer par QR Code", key=f"payer_{ticket[0]}"):
                            st.session_state.qr_ticket = ticket[0]
                            st.rerun()

                        if st.session_state.get("qr_ticket") == ticket[0]:
                            st.write("**Scannez ce QR code avec votre téléphone :**")
                            st.image(generate_qr(ticket[0], ticket[5]), width=220)
                            st.info("Paiement de démonstration : le QR affiche les détails du ticket, sans transfert bancaire.")

                            if st.button("Confirmer le paiement", key=f"confirm_{ticket[0]}"):
                                execute("""
                                    INSERT INTO paiement
                                    (id_ticket, montant, mode_paiement,
                                     date_paiement, statut)
                                    VALUES (%s, %s, %s, %s, %s)
                                """, (
                                    ticket[0], ticket[5], "QR Code",
                                    date.today(), "paye"
                                ))

                                del st.session_state.qr_ticket
                                st.success("Paiement confirmé !")
                                st.rerun()

                    else:
                        st.success("Paiement déjà effectué.")

                    if st.button("Annuler réservation", key=f"annuler_{ticket[0]}"):
                        execute("""
                            UPDATE ticket
                            SET statut = 'annule'
                            WHERE id_ticket = %s AND id_client = %s
                        """, (ticket[0], uid))

                        st.success("Réservation annulée.")
                        st.rerun()

                elif ticket[4] == "annule":
                    st.warning("Cette réservation est déjà annulée.")
                else:
                    st.info("Cette réservation ne peut plus être annulée.")

                st.divider()
        elif menu == "Mon profil":
            with st.form("profile"):
                n = st.text_input("Nom", nom)
                p = st.text_input("Prénom", prenom)
                e = st.text_input("Email", email)
                submit = st.form_submit_button("Modifier")

            if submit:
                try:
                    execute("""
                        UPDATE client SET nom=%s, prenom=%s, email=%s
                        WHERE id_client=%s
                    """, (n, p, e, uid))
                    st.success("Profil modifié.")
                except Exception:
                    conn.rollback()
                    st.error("Email déjà utilisé ou invalide.")

    # ADMIN
    elif role == "admin":
        menu = st.sidebar.radio("Administration", [
            "Films", "Séances", "Tarifs", "Salles",
            "Clients", "Réservations", "Paiements", "Remboursements"
        ])

        if menu == "Films":
            st.subheader("Gestion des films")
            genres = read("SELECT id_genre, libelle FROM genre")
            gd = {g[1]: g[0] for g in genres}

            with st.form("film"):
                titre = st.text_input("Titre")
                duree = st.number_input("Durée", min_value=1)
                annee = st.number_input("Année", min_value=1900, max_value=2100)
                realisateur = st.text_input("Réalisateur")
                synopsis = st.text_area("Synopsis")
                age = st.number_input("Âge minimum", min_value=0, max_value=18)
                genre = st.selectbox("Genre", list(gd))
                submit = st.form_submit_button("Ajouter")

            if submit and titre:
                execute("""
                    INSERT INTO film
                    (titre,duree,annee,realisateur,synopsis,age_min,id_genre)
                    VALUES (%s,%s,%s,%s,%s,%s,%s)
                """, (titre,duree,annee,realisateur,synopsis,age,gd[genre]))
                st.success("Film ajouté.")

            st.dataframe(read("SELECT * FROM film"))

        elif menu == "Séances":
            st.subheader("Gestion des séances")
            films = read("SELECT id_film,titre FROM film")
            salles = read("SELECT id_salle,nom FROM salle")

            if films and salles:
                fd = {f[1]: f[0] for f in films}
                sd = {s[1]: s[0] for s in salles}

                with st.form("seance"):
                    film = st.selectbox("Film", list(fd))
                    salle = st.selectbox("Salle", list(sd))
                    d = st.date_input("Date")
                    h = st.time_input("Heure")
                    submit = st.form_submit_button("Ajouter")

                if submit:
                    execute("""
                        INSERT INTO seance
                        (id_film,id_salle,date_seance,heure_seance)
                        VALUES (%s,%s,%s,%s)
                    """, (fd[film],sd[salle],d,h))
                    st.success("Séance ajoutée.")

            st.dataframe(read("SELECT * FROM seance"))

        elif menu == "Tarifs":
            st.subheader("Gestion des tarifs")
            with st.form("tarif"):
                libelle = st.text_input("Nom du tarif")
                prix = st.number_input("Prix", min_value=0.0)
                submit = st.form_submit_button("Ajouter")

            if submit and libelle:
                execute("INSERT INTO tarif(libelle,prix) VALUES(%s,%s)", (libelle,prix))
                st.success("Tarif ajouté.")

            st.dataframe(read("SELECT * FROM tarif"))

        elif menu == "Salles":
            st.subheader("Gestion des salles et sièges")
            with st.form("salle"):
                nom_salle = st.text_input("Nom")
                capacite = st.number_input("Capacité", min_value=1)
                type_salle = st.text_input("Type")
                submit = st.form_submit_button("Ajouter salle")

            if submit and nom_salle:
                execute("""
                    INSERT INTO salle(nom,capacite,type)
                    VALUES(%s,%s,%s)
                """, (nom_salle,capacite,type_salle))
                st.success("Salle ajoutée.")

            st.dataframe(read("SELECT * FROM salle"))

            salles = read("SELECT id_salle,nom FROM salle")
            if salles:
                sd = {s[1]: s[0] for s in salles}
                with st.form("siege"):
                    salle = st.selectbox("Salle", list(sd))
                    rangee = st.text_input("Rangée")
                    numero = st.number_input("Numéro", min_value=1)
                    type_siege = st.selectbox("Type", ["Standard","VIP"])
                    submit = st.form_submit_button("Ajouter siège")

                if submit and rangee:
                    execute("""
                        INSERT INTO siege(id_salle,rangee,numero,type)
                        VALUES(%s,%s,%s,%s)
                    """, (sd[salle],rangee,numero,type_siege))
                    st.success("Siège ajouté.")

            st.dataframe(read("SELECT * FROM siege"))

        elif menu == "Clients":
            st.subheader("Liste des clients")
            st.dataframe(read("""
                SELECT id_client,nom,prenom,email,telephone,role
                FROM client
            """))

        elif menu == "Réservations":
            st.subheader("Gestion des réservations")
            st.dataframe(read("""
                SELECT t.id_ticket,c.nom,f.titre,t.statut
                FROM ticket t
                JOIN client c ON t.id_client=c.id_client
                JOIN seance se ON t.id_seance=se.id_seance
                JOIN film f ON se.id_film=f.id_film
            """))

            tickets = read("SELECT id_ticket FROM ticket")
            if tickets:
                ids = [t[0] for t in tickets]
                ticket = st.selectbox("Ticket", ids)
                statut = st.selectbox("Statut", ["en_attente","valide","annule"])
                if st.button("Modifier statut"):
                    execute("UPDATE ticket SET statut=%s WHERE id_ticket=%s", (statut,ticket))
                    st.success("Statut modifié.")

        elif menu == "Paiements":
            st.subheader("Paiements")
            tickets = read("""
                SELECT t.id_ticket,ta.prix
                FROM ticket t
                JOIN tarif ta ON t.id_tarif=ta.id_tarif
                WHERE t.statut='valide'
                AND NOT EXISTS (
                    SELECT 1 FROM paiement p WHERE p.id_ticket=t.id_ticket
                )
            """)

            if tickets:
                td = {f"Ticket {t[0]} - {t[1]} DH": t for t in tickets}
                choix = st.selectbox("Ticket", list(td))
                mode = st.selectbox("Mode", ["Espèces","Carte","En ligne"])
                if st.button("Enregistrer paiement"):
                    t = td[choix]
                    execute("""
                        INSERT INTO paiement(id_ticket,montant,mode_paiement,statut)
                        VALUES(%s,%s,%s,%s)
                    """, (t[0],t[1],mode,"payé"))
                    st.success("Paiement enregistré.")

            st.dataframe(read("SELECT * FROM paiement"))

        elif menu == "Remboursements":
            st.subheader("Remboursements")
            tickets = read("""
                SELECT t.id_ticket,ta.prix
                FROM ticket t
                JOIN tarif ta ON t.id_tarif=ta.id_tarif
                WHERE NOT EXISTS (
                    SELECT 1 FROM remboursement r
                    WHERE r.id_ticket=t.id_ticket
                )
            """)

            if tickets:
                td = {f"Ticket {t[0]} - {t[1]} DH": t for t in tickets}
                choix = st.selectbox("Ticket", list(td))
                motif = st.text_input("Motif")
                if st.button("Enregistrer remboursement"):
                    t = td[choix]
                    execute("""
                        INSERT INTO remboursement(id_ticket,montant,motif)
                        VALUES(%s,%s,%s)
                    """, (t[0],t[1],motif))
                    st.success("Remboursement enregistré.")

            st.dataframe(read("SELECT * FROM remboursement"))

conn.close()
=======

import streamlit as st
import psycopg2
import hashlib
from datetime import date
import qrcode
from io import BytesIO

st.set_page_config(page_title="CINECLUB", page_icon="🎬")

# DATABASE
conn = psycopg2.connect(
    host="localhost",
    database="cinema",
    user="postgres",
    password="h ouiame b",
    port="5432",
    options="-c client_encoding=UTF8"
)

def read(sql, params=()):
    cur = conn.cursor()
    cur.execute(sql, params)
    data = cur.fetchall()
    cur.close()
    return data

def execute(sql, params=()):
    cur = conn.cursor()
    cur.execute(sql, params)
    conn.commit()
    cur.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()
def generate_qr(ticket_id, amount):
    data = f"CINECLUB|Ticket:{ticket_id}|Amount:{amount} DH"

    qr = qrcode.make(data)

    image = BytesIO()
    qr.save(image, format="PNG")
    image.seek(0)

    return image

if "user" not in st.session_state:
    st.session_state.user = None

st.title("🎬 CINECLUB")

# LOGIN / REGISTER
if st.session_state.user is None:

    page = st.radio("", ["Connexion", "Inscription"], horizontal=True)

    if page == "Inscription":
        with st.form("register"):
            nom = st.text_input("Nom")
            prenom = st.text_input("Prénom")
            email = st.text_input("Email")
            telephone = st.text_input("Téléphone")
            password = st.text_input("Mot de passe", type="password")
            submit = st.form_submit_button("S'inscrire")

        if submit:
            if not all([nom, prenom, email, telephone, password]):
                st.error("Remplissez tous les champs.")
            elif read("SELECT id_client FROM client WHERE email=%s", (email,)):
                st.error("Email déjà utilisé.")
            else:
                execute("""
                    INSERT INTO client
                    (nom, prenom, email, telephone, mot_de_passe_hash)
                    VALUES (%s,%s,%s,%s,%s)
                """, (nom, prenom, email, telephone, hash_password(password)))
                st.success("Compte créé ! Connectez-vous.")

    else:
        with st.form("login"):
            email = st.text_input("Email")
            password = st.text_input("Mot de passe", type="password")
            submit = st.form_submit_button("Se connecter")

        if submit:
            user = read("""
                SELECT id_client, nom, prenom, email,
                       mot_de_passe_hash, role
                FROM client WHERE email=%s
            """, (email,))

            if user and user[0][4] == hash_password(password):
                st.session_state.user = user[0]
                st.rerun()
            else:
                st.error("Email ou mot de passe incorrect.")

# CONNECTED SPACE
else:
    user = st.session_state.user
    uid, nom, prenom, email, password, role = user

    st.sidebar.write(f"Bienvenue {prenom}")

    if st.sidebar.button("Déconnexion"):
        st.session_state.user = None
        st.rerun()

    # CLIENT
    if role == "client":
        menu = st.sidebar.radio(
            "Menu",
            ["Films", "Réserver", "Mes tickets", "Mon profil"]
        )

        if menu == "Films":
            films = read("""
                SELECT f.titre, f.duree, f.annee, g.libelle
                FROM film f
                LEFT JOIN genre g ON f.id_genre=g.id_genre
            """)
            st.subheader("Films")
            for f in films:
                st.write(f"🎬 {f[0]} | {f[1]} min | {f[2]} | {f[3]}")

        elif menu == "Réserver":
            seances = read("""
                SELECT se.id_seance, f.titre, se.date_seance,
                       se.heure_seance, sa.nom
                FROM seance se
                JOIN film f ON se.id_film=f.id_film
                JOIN salle sa ON se.id_salle=sa.id_salle
            """)
            tarifs = read("SELECT id_tarif, libelle, prix FROM tarif")

            if seances and tarifs:
                sd = {f"{s[1]} - {s[2]} - {s[3]} - {s[4]}": s[0] for s in seances}
                td = {f"{t[1]} - {t[2]} DH": t[0] for t in tarifs}

                choix = st.selectbox("Séance", list(sd))
                sieges = read("""
                    SELECT si.id_siege, si.rangee, si.numero
                    FROM siege si
                    JOIN seance se ON si.id_salle=se.id_salle
                    WHERE se.id_seance=%s
                    AND NOT EXISTS (
                        SELECT 1 FROM ticket t
                        WHERE t.id_seance=se.id_seance
                        AND t.id_siege=si.id_siege
                        AND t.statut IN ('en_attente','valide')
                    )
                """, (sd[choix],))

                if sieges:
                    seat = {f"{s[1]}-{s[2]}": s[0] for s in sieges}
                    selected_seat = st.selectbox("Siège", list(seat))
                    tariff = st.selectbox("Tarif", list(td))

                    if st.button("Réserver"):
                        try:
                            execute("""
                                INSERT INTO ticket
                                (id_seance,id_siege,id_client,id_tarif,statut)
                                VALUES (%s,%s,%s,%s,'valide')
                            """, (sd[choix], seat[selected_seat], uid, td[tariff]))
                            st.success("Réservation réussie !")
                        except Exception:
                            conn.rollback()
                            st.error("Siège déjà réservé.")
                else:
                    st.warning("Aucun siège disponible.")
            else:
                st.info("Aucune séance ou tarif disponible.")

        
        elif menu == "Mes tickets":
            st.subheader("Mes tickets")

            tickets = read("""
                SELECT t.id_ticket, f.titre, s.date_seance,
                       s.heure_seance, t.statut, ta.prix, p.id_paiement
                FROM ticket t
                JOIN seance s ON t.id_seance = s.id_seance
                JOIN film f ON s.id_film = f.id_film
                JOIN tarif ta ON t.id_tarif = ta.id_tarif
                LEFT JOIN paiement p ON p.id_ticket = t.id_ticket
                WHERE t.id_client = %s
                ORDER BY t.id_ticket DESC
            """, (uid,))

            if not tickets:
                st.info("Vous n'avez aucune réservation.")

            for ticket in tickets:
                st.write(f"**Ticket N° :** {ticket[0]}")
                st.write(f"**Film :** {ticket[1]}")
                st.write(f"**Date :** {ticket[2]}")
                st.write(f"**Heure :** {ticket[3]}")
                st.write(f"**Statut :** {ticket[4]}")
                st.write(f"**Prix :** {ticket[5]} DH")

                if ticket[4] == "valide" and ticket[2] >= date.today():

                    if ticket[6] is None:
                        if st.button("Payer par QR Code", key=f"payer_{ticket[0]}"):
                            st.session_state.qr_ticket = ticket[0]
                            st.rerun()

                        if st.session_state.get("qr_ticket") == ticket[0]:
                            st.write("**Scannez ce QR code avec votre téléphone :**")
                            st.image(generate_qr(ticket[0], ticket[5]), width=220)
                            st.info("Paiement de démonstration : le QR affiche les détails du ticket, sans transfert bancaire.")

                            if st.button("Confirmer le paiement", key=f"confirm_{ticket[0]}"):
                                execute("""
                                    INSERT INTO paiement
                                    (id_ticket, montant, mode_paiement,
                                     date_paiement, statut)
                                    VALUES (%s, %s, %s, %s, %s)
                                """, (
                                    ticket[0], ticket[5], "QR Code",
                                    date.today(), "paye"
                                ))

                                del st.session_state.qr_ticket
                                st.success("Paiement confirmé !")
                                st.rerun()

                    else:
                        st.success("Paiement déjà effectué.")

                    if st.button("Annuler réservation", key=f"annuler_{ticket[0]}"):
                        execute("""
                            UPDATE ticket
                            SET statut = 'annule'
                            WHERE id_ticket = %s AND id_client = %s
                        """, (ticket[0], uid))

                        st.success("Réservation annulée.")
                        st.rerun()

                elif ticket[4] == "annule":
                    st.warning("Cette réservation est déjà annulée.")
                else:
                    st.info("Cette réservation ne peut plus être annulée.")

                st.divider()
        elif menu == "Mon profil":
            with st.form("profile"):
                n = st.text_input("Nom", nom)
                p = st.text_input("Prénom", prenom)
                e = st.text_input("Email", email)
                submit = st.form_submit_button("Modifier")

            if submit:
                try:
                    execute("""
                        UPDATE client SET nom=%s, prenom=%s, email=%s
                        WHERE id_client=%s
                    """, (n, p, e, uid))
                    st.success("Profil modifié.")
                except Exception:
                    conn.rollback()
                    st.error("Email déjà utilisé ou invalide.")

    # ADMIN
    elif role == "admin":
        menu = st.sidebar.radio("Administration", [
            "Films", "Séances", "Tarifs", "Salles",
            "Clients", "Réservations", "Paiements", "Remboursements"
        ])

        if menu == "Films":
            st.subheader("Gestion des films")
            genres = read("SELECT id_genre, libelle FROM genre")
            gd = {g[1]: g[0] for g in genres}

            with st.form("film"):
                titre = st.text_input("Titre")
                duree = st.number_input("Durée", min_value=1)
                annee = st.number_input("Année", min_value=1900, max_value=2100)
                realisateur = st.text_input("Réalisateur")
                synopsis = st.text_area("Synopsis")
                age = st.number_input("Âge minimum", min_value=0, max_value=18)
                genre = st.selectbox("Genre", list(gd))
                submit = st.form_submit_button("Ajouter")

            if submit and titre:
                execute("""
                    INSERT INTO film
                    (titre,duree,annee,realisateur,synopsis,age_min,id_genre)
                    VALUES (%s,%s,%s,%s,%s,%s,%s)
                """, (titre,duree,annee,realisateur,synopsis,age,gd[genre]))
                st.success("Film ajouté.")

            st.dataframe(read("SELECT * FROM film"))

        elif menu == "Séances":
            st.subheader("Gestion des séances")
            films = read("SELECT id_film,titre FROM film")
            salles = read("SELECT id_salle,nom FROM salle")

            if films and salles:
                fd = {f[1]: f[0] for f in films}
                sd = {s[1]: s[0] for s in salles}

                with st.form("seance"):
                    film = st.selectbox("Film", list(fd))
                    salle = st.selectbox("Salle", list(sd))
                    d = st.date_input("Date")
                    h = st.time_input("Heure")
                    submit = st.form_submit_button("Ajouter")

                if submit:
                    execute("""
                        INSERT INTO seance
                        (id_film,id_salle,date_seance,heure_seance)
                        VALUES (%s,%s,%s,%s)
                    """, (fd[film],sd[salle],d,h))
                    st.success("Séance ajoutée.")

            st.dataframe(read("SELECT * FROM seance"))

        elif menu == "Tarifs":
            st.subheader("Gestion des tarifs")
            with st.form("tarif"):
                libelle = st.text_input("Nom du tarif")
                prix = st.number_input("Prix", min_value=0.0)
                submit = st.form_submit_button("Ajouter")

            if submit and libelle:
                execute("INSERT INTO tarif(libelle,prix) VALUES(%s,%s)", (libelle,prix))
                st.success("Tarif ajouté.")

            st.dataframe(read("SELECT * FROM tarif"))

        elif menu == "Salles":
            st.subheader("Gestion des salles et sièges")
            with st.form("salle"):
                nom_salle = st.text_input("Nom")
                capacite = st.number_input("Capacité", min_value=1)
                type_salle = st.text_input("Type")
                submit = st.form_submit_button("Ajouter salle")

            if submit and nom_salle:
                execute("""
                    INSERT INTO salle(nom,capacite,type)
                    VALUES(%s,%s,%s)
                """, (nom_salle,capacite,type_salle))
                st.success("Salle ajoutée.")

            st.dataframe(read("SELECT * FROM salle"))

            salles = read("SELECT id_salle,nom FROM salle")
            if salles:
                sd = {s[1]: s[0] for s in salles}
                with st.form("siege"):
                    salle = st.selectbox("Salle", list(sd))
                    rangee = st.text_input("Rangée")
                    numero = st.number_input("Numéro", min_value=1)
                    type_siege = st.selectbox("Type", ["Standard","VIP"])
                    submit = st.form_submit_button("Ajouter siège")

                if submit and rangee:
                    execute("""
                        INSERT INTO siege(id_salle,rangee,numero,type)
                        VALUES(%s,%s,%s,%s)
                    """, (sd[salle],rangee,numero,type_siege))
                    st.success("Siège ajouté.")

            st.dataframe(read("SELECT * FROM siege"))

        elif menu == "Clients":
            st.subheader("Liste des clients")
            st.dataframe(read("""
                SELECT id_client,nom,prenom,email,telephone,role
                FROM client
            """))

        elif menu == "Réservations":
            st.subheader("Gestion des réservations")
            st.dataframe(read("""
                SELECT t.id_ticket,c.nom,f.titre,t.statut
                FROM ticket t
                JOIN client c ON t.id_client=c.id_client
                JOIN seance se ON t.id_seance=se.id_seance
                JOIN film f ON se.id_film=f.id_film
            """))

            tickets = read("SELECT id_ticket FROM ticket")
            if tickets:
                ids = [t[0] for t in tickets]
                ticket = st.selectbox("Ticket", ids)
                statut = st.selectbox("Statut", ["en_attente","valide","annule"])
                if st.button("Modifier statut"):
                    execute("UPDATE ticket SET statut=%s WHERE id_ticket=%s", (statut,ticket))
                    st.success("Statut modifié.")

        elif menu == "Paiements":
            st.subheader("Paiements")
            tickets = read("""
                SELECT t.id_ticket,ta.prix
                FROM ticket t
                JOIN tarif ta ON t.id_tarif=ta.id_tarif
                WHERE t.statut='valide'
                AND NOT EXISTS (
                    SELECT 1 FROM paiement p WHERE p.id_ticket=t.id_ticket
                )
            """)

            if tickets:
                td = {f"Ticket {t[0]} - {t[1]} DH": t for t in tickets}
                choix = st.selectbox("Ticket", list(td))
                mode = st.selectbox("Mode", ["Espèces","Carte","En ligne"])
                if st.button("Enregistrer paiement"):
                    t = td[choix]
                    execute("""
                        INSERT INTO paiement(id_ticket,montant,mode_paiement,statut)
                        VALUES(%s,%s,%s,%s)
                    """, (t[0],t[1],mode,"payé"))
                    st.success("Paiement enregistré.")

            st.dataframe(read("SELECT * FROM paiement"))

        elif menu == "Remboursements":
            st.subheader("Remboursements")
            tickets = read("""
                SELECT t.id_ticket,ta.prix
                FROM ticket t
                JOIN tarif ta ON t.id_tarif=ta.id_tarif
                WHERE NOT EXISTS (
                    SELECT 1 FROM remboursement r
                    WHERE r.id_ticket=t.id_ticket
                )
            """)

            if tickets:
                td = {f"Ticket {t[0]} - {t[1]} DH": t for t in tickets}
                choix = st.selectbox("Ticket", list(td))
                motif = st.text_input("Motif")
                if st.button("Enregistrer remboursement"):
                    t = td[choix]
                    execute("""
                        INSERT INTO remboursement(id_ticket,montant,motif)
                        VALUES(%s,%s,%s)
                    """, (t[0],t[1],motif))
                    st.success("Remboursement enregistré.")

            st.dataframe(read("SELECT * FROM remboursement"))

conn.close()
>>>>>>> 6057262 (Major project updates)
