import streamlit as st
from database import read, execute

st.title("🏢 Gestion des salles")

with st.form("salle"):
    nom = st.text_input("Nom de la salle")
    capacite = st.number_input("Capacité", min_value=1, step=1)
    type_salle = st.selectbox("Type de salle", ["Standard", "VIP", "IMAX"])
    submit = st.form_submit_button("Ajouter la salle")

if submit:
    if not nom:
        st.error("Entrez le nom de la salle.")
    else:
        execute("INSERT INTO salle (nom, capacite, type) VALUES (%s, %s, %s)",
                (nom, capacite, type_salle))
        st.success("Salle ajoutée !")
        st.rerun()

st.subheader("Liste des salles")
st.dataframe(read("SELECT id_salle, nom, capacite, type FROM salle ORDER BY id_salle"))
