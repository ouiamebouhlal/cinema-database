import streamlit as st
from database import read

st.title("👥 Gestion des clients")

clients = read("""
    SELECT id_client, nom, prenom, email, telephone, date_inscription, role
    FROM client ORDER BY id_client
""")

if clients:
    st.dataframe(clients)
else:
    st.info("Aucun client enregistré.")
