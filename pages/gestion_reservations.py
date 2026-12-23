import psycopg2
import streamlit as st
from database import read, table, execute

st.title("Gestion des réservations")

tab1, tab2 = st.tabs(["Liste", "Modifier le statut"])

with tab1:
    st.dataframe(table("""
        SELECT t.id_ticket, c.nom, c.prenom, f.titre AS film, s.date_seance,
               s.heure_seance, si.rangee, si.numero, ta.prix, t.statut
        FROM ticket t
        JOIN client c ON t.id_client = c.id_client
        JOIN seance s ON t.id_seance = s.id_seance
        JOIN film f ON s.id_film = f.id_film
        JOIN siege si ON t.id_siege = si.id_siege
        JOIN tarif ta ON t.id_tarif = ta.id_tarif
        ORDER BY t.id_ticket DESC
    """), hide_index=True)

with tab2:
    choix = {f"Ticket {i} - {s}": i
             for i, s in read("SELECT id_ticket, statut FROM ticket ORDER BY id_ticket")}
    ticket = st.selectbox("Ticket", list(choix))
    statut = st.selectbox("Nouveau statut", ["en_attente", "valide", "annule"])

    if st.button("Modifier") and ticket:
        try:
            # remove the expiry so app.py does not cancel it again
            execute("UPDATE ticket SET statut=%s, date_expiration=NULL WHERE id_ticket=%s",
                    (statut, choix[ticket]))
            st.rerun()
        except psycopg2.IntegrityError:
            st.error("Siège déjà pris par un autre ticket.")