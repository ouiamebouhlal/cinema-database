import streamlit as st
from database import read, execute, hash_password

st.title("🎬 CINECLUB")
st.subheader("Bienvenue !")

page = st.radio("Choisissez une option", ["Connexion", "Inscription"], horizontal=True)

# INSCRIPTION
if page == "Inscription":
    with st.form("register"):
        nom = st.text_input("Nom")
        prenom = st.text_input("Prénom")
        email = st.text_input("Email")
        telephone = st.text_input("Téléphone")
        password = st.text_input("Mot de passe", type="password")
        submit = st.form_submit_button("S'inscrire")

    if submit:
        if not all([nom, prenom, email, telephone, password]):
            st.error("Remplissez tous les champs.")
        elif read("SELECT id_client FROM client WHERE email=%s", (email,)):
            st.error("Email déjà utilisé.")
        else:
            execute("""
                INSERT INTO client (nom, prenom, email, telephone, mot_de_passe_hash)
                VALUES (%s, %s, %s, %s, %s)
            """, (nom, prenom, email, telephone, hash_password(password)))
            st.success("Compte créé ! Connectez-vous.")

# CONNEXION
else:
    with st.form("login"):
        email = st.text_input("Email")
        password = st.text_input("Mot de passe", type="password")
        submit = st.form_submit_button("Se connecter")

    if submit:
        user = read("""
            SELECT id_client, nom, prenom, email, mot_de_passe_hash, role
            FROM client WHERE email=%s
        """, (email,))

        if user and user[0][4] == hash_password(password):
            st.session_state.user = user[0]
            st.rerun()
        else:
            st.error("Email ou mot de passe incorrect.")
