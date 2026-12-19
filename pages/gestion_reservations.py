import streamlit as st
from database import read, table, execute

st.title("🎟️ Gestion des réservations")

tab1, tab2 = st.tabs(["📋 Liste", "✏️ Modifier le statut"])

with tab1:
    reservations = table("""
        SELECT t.id_ticket, c.nom, c.prenom, f.titre AS film, s.date_seance,
               s.heure_seance, si.rangee, si.numero, ta.prix, t.statut
        FROM ticket t
        JOIN client c ON t.id_client = c.id_client
        JOIN seance s ON t.id_seance = s.id_seance
        JOIN film f ON s.id_film = f.id_film
        JOIN siege si ON t.id_siege = si.id_siege
        JOIN tarif ta ON t.id_tarif = ta.id_tarif
        ORDER BY t.id_ticket DESC
    """)
    if reservations.empty:
        st.info("Aucune réservation enregistrée.")
    else:
        st.dataframe(reservations, hide_index=True)

with tab2:
    tickets = read("SELECT id_ticket, statut FROM ticket ORDER BY id_ticket")

    if not tickets:
        st.info("Aucun ticket à modifier.")
    else:
        choix = {f"Ticket {t[0]} - {t[1]}": t[0] for t in tickets}
        ticket = st.selectbox("Choisir un ticket", list(choix))
        statut = st.selectbox("Nouveau statut", ["en_attente", "valide", "annule"])

        if st.button("Modifier"):
            execute("UPDATE ticket SET statut = %s WHERE id_ticket = %s", (statut, choix[ticket]))
            st.success("Statut modifié !")
            st.rerun()