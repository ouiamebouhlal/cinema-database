import streamlit as st
from database import read, table

st.title("Tableau de bord")


def count(sql):
    return read(sql)[0][0]


st.metric("Films", count("SELECT COUNT(*) FROM film"))
st.metric("Clients", count("SELECT COUNT(*) FROM client WHERE role='client'"))
st.metric("Réservations", count("SELECT COUNT(*) FROM ticket"))
st.metric("Paiements", count("SELECT COUNT(*) FROM paiement"))

ca = count("""
    SELECT COALESCE((SELECT SUM(montant) FROM paiement), 0)
         - COALESCE((SELECT SUM(montant) FROM remboursement), 0)
""")
st.metric("Chiffre d'affaires", f"{ca} DH")

st.subheader("Dernières réservations")
st.dataframe(table("""
    SELECT t.id_ticket, c.nom, f.titre, t.statut
    FROM ticket t
    JOIN client c ON t.id_client = c.id_client
    JOIN seance s ON t.id_seance = s.id_seance
    JOIN film f ON s.id_film = f.id_film
    ORDER BY t.id_ticket DESC LIMIT 5
"""), hide_index=True)