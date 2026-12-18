import streamlit as st
from database import read, execute

st.title("💰 Gestion des tarifs")

with st.form("tarif"):
    libelle = st.text_input("Nom du tarif")
    prix = st.number_input("Prix (DH)", min_value=0.0, step=5.0)
    submit = st.form_submit_button("Ajouter le tarif")

if submit:
    if not libelle:
        st.error("Entrez le nom du tarif.")
    else:
        execute("INSERT INTO tarif (libelle, prix) VALUES (%s, %s)", (libelle, prix))
        st.success("Tarif ajouté !")
        st.rerun()

st.subheader("Liste des tarifs")
st.dataframe(read("SELECT id_tarif, libelle, prix FROM tarif ORDER BY id_tarif"))
