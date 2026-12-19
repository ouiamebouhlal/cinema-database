import streamlit as st
from database import table

st.title("👥 Gestion des clients")

clients = table("""
    SELECT id_client, nom, prenom, email, telephone, date_inscription, role
    FROM client ORDER BY id_client
""")

if clients.empty:
    st.info("Aucun client enregistré.")
else:
    st.dataframe(clients, hide_index=True)