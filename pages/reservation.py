import streamlit as st
from database import read, execute

st.title("🎟️ Réserver un ticket")
uid = st.session_state.user[0]

seances = read("""
    SELECT se.id_seance, f.titre, se.date_seance, se.heure_seance
    FROM seance se JOIN film f ON se.id_film = f.id_film
    WHERE se.statut = 'programmee' AND se.date_seance >= CURRENT_DATE
""")
tarifs = read("SELECT id_tarif, libelle, prix FROM tarif")

if not (seances and tarifs):
    st.info("Aucune séance ou tarif disponible.")
    st.stop()

sd = {f"{s[1]} - {s[2]} - {s[3]}": s[0] for s in seances}
td = {f"{t[1]} - {t[2]} DH": t[0] for t in tarifs}

choix = st.selectbox("Séance", list(sd))

sieges = read("""
    SELECT si.id_siege, si.rangee, si.numero
    FROM siege si JOIN seance se ON si.id_salle = se.id_salle
    WHERE se.id_seance = %s AND NOT EXISTS (
        SELECT 1 FROM ticket t
        WHERE t.id_seance = se.id_seance AND t.id_siege = si.id_siege
        AND t.statut IN ('en_attente', 'valide'))
""", (sd[choix],))

if not sieges:
    st.warning("Aucun siège disponible.")
    st.stop()

st.caption(f"{len(sieges)} places libres")

seats = {f"{s[1]}-{s[2]}": s[0] for s in sieges}
col1, col2 = st.columns(2)
seat = col1.selectbox("Siège", list(seats))
tarif = col2.selectbox("Tarif", list(td))
mode = st.radio("Paiement", ["En ligne", "Espèces"], horizontal=True)

if st.button("Réserver", type="primary"):
    en_ligne = mode == "En ligne"

    # online: expires in 10 minutes / cash: no expiration (pay at the cashier)
    execute("""
        INSERT INTO ticket
        (id_seance, id_siege, id_client, id_tarif, statut, date_expiration)
        VALUES (%s, %s, %s, %s, 'en_attente',
                CASE WHEN %s THEN CURRENT_TIMESTAMP + INTERVAL '10 minutes' END)
    """, (sd[choix], seats[seat], uid, td[tarif], en_ligne))

    st.success("Réservation réussie ! " +
               ("Payez dans les 10 minutes." if en_ligne else "Payez à la caisse."))