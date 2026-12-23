import psycopg2
import streamlit as st
from database import read, execute

st.title("Réserver un ticket")

# future sessions only
seances = read("""
    SELECT se.id_seance, f.titre, se.date_seance, se.heure_seance, sa.nom
    FROM seance se
    JOIN film f ON se.id_film = f.id_film
    JOIN salle sa ON se.id_salle = sa.id_salle
    WHERE se.statut = 'programmee'
    AND se.date_seance + se.heure_seance > CURRENT_TIMESTAMP AT TIME ZONE 'Africa/Casablanca'
    ORDER BY se.date_seance, se.heure_seance
""")
tarifs = read("SELECT id_tarif, libelle, prix FROM tarif")

if not (seances and tarifs):
    st.info("Aucune séance ou tarif disponible.")
    st.stop()

sd = {f"{s[1]} - {s[2]} - {s[3]:%H:%M} - {s[4]}": s[0] for s in seances}
td = {f"{t[1]} - {t[2]} DH": t[0] for t in tarifs}
seance = sd[st.selectbox("Séance", list(sd))]

# free seats only
sieges = read("""
    SELECT si.id_siege, si.rangee, si.numero
    FROM siege si JOIN seance se ON si.id_salle = se.id_salle
    WHERE se.id_seance = %s AND NOT EXISTS (
        SELECT 1 FROM ticket t
        WHERE t.id_seance = se.id_seance AND t.id_siege = si.id_siege
        AND t.statut IN ('en_attente', 'valide'))
    ORDER BY si.rangee, si.numero
""", (seance,))

if not sieges:
    st.warning("Aucun siège disponible.")
    st.stop()

seats = {f"{s[1]}-{s[2]}": s[0] for s in sieges}
siege = seats[st.selectbox("Siège", list(seats))]
tarif = td[st.selectbox("Tarif", list(td))]
en_ligne = st.radio("Paiement", ["En ligne", "Espèces"]) == "En ligne"

if st.button("Réserver"):
    try:
        # online: expires in 10 minutes, cash: no expiry
        execute("""
            INSERT INTO ticket (id_seance, id_siege, id_client, id_tarif, date_expiration)
            VALUES (%s, %s, %s, %s,
                    CASE WHEN %s THEN CURRENT_TIMESTAMP + INTERVAL '10 minutes' END)
        """, (seance, siege, st.session_state.user[0], tarif, en_ligne))
        st.success("Réservé ! " + ("Payez dans les 10 minutes." if en_ligne else "Payez à la caisse."))
    except psycopg2.IntegrityError:
        st.error("Siège déjà pris.")