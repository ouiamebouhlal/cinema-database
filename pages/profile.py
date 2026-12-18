import streamlit as st
from database import execute

st.title("👤 Mon profil")

uid, nom, prenom, email, password_hash, role = st.session_state.user

with st.form("profile"):
    n = st.text_input("Nom", nom)
    p = st.text_input("Prénom", prenom)
    e = st.text_input("Email", email)
    submit = st.form_submit_button("Modifier")

if submit:
    try:
        execute("UPDATE client SET nom=%s, prenom=%s, email=%s WHERE id_client=%s",
                (n, p, e, uid))
        st.session_state.user = (uid, n, p, e, password_hash, role)
        st.success("Profil modifié.")
    except Exception:
        st.error("Email déjà utilisé ou invalide.")
