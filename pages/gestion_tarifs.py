import streamlit as st
from database import table, execute

st.title("💰 Gestion des tarifs")

tab1, tab2 = st.tabs(["📋 Liste", "➕ Ajouter"])

with tab1:
    st.dataframe(table("SELECT id_tarif, libelle, prix FROM tarif ORDER BY id_tarif"),
                 hide_index=True)

with tab2:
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