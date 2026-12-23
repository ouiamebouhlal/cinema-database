import streamlit as st
from database import table

st.title("Gestion des clients")

st.dataframe(table("""
    SELECT id_client, nom, prenom, email, telephone, date_inscription, role
    FROM client ORDER BY id_client
"""), hide_index=True)