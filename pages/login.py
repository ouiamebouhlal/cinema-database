import streamlit as st
from database import read, execute, hash_password

tab1, tab2 = st.tabs(["Connexion", "Inscription"])

with tab1, st.form("login"):
    email = st.text_input("Email")
    password = st.text_input("Mot de passe", type="password")
    if st.form_submit_button("Se connecter"):
        user = read("""SELECT id_client, nom, prenom, email, mot_de_passe_hash, role
                       FROM client WHERE email=%s""", (email,))
        if user and user[0][4] == hash_password(password):
            st.session_state.user = user[0]
            st.rerun()
        st.error("Email ou mot de passe incorrect.")

with tab2, st.form("register"):
    nom = st.text_input("Nom")
    prenom = st.text_input("Prénom")
    mail = st.text_input("Email")
    tel = st.text_input("Téléphone")
    mdp = st.text_input("Mot de passe", type="password")
    if st.form_submit_button("S'inscrire"):
        if not all([nom, prenom, mail, tel, mdp]):
            st.error("Remplissez tous les champs.")
        elif read("SELECT 1 FROM client WHERE email=%s", (mail,)):
            st.error("Email déjà utilisé.")
        else:
            execute("""INSERT INTO client (nom, prenom, email, telephone, mot_de_passe_hash)
                       VALUES (%s, %s, %s, %s, %s)""",
                    (nom, prenom, mail, tel, hash_password(mdp)))
            st.success("Compte créé ! Connectez-vous.")