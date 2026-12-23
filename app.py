import streamlit as st
from database import execute

st.session_state.setdefault("user", None)

# cancel unpaid online reservations
execute("""UPDATE ticket SET statut='annule'
           WHERE statut='en_attente' AND date_expiration <= CURRENT_TIMESTAMP""")

st.title("CINECLUB")

PAGES = {
    "client": ["films", "reservation", "tickets", "profile"],
    "admin": ["dashboard", "gestion_films", "gestion_seances", "gestion_tarifs",
              "gestion_salles", "gestion_clients", "gestion_reservations",
              "gestion_paiements", "gestion_remboursements"],
}

user = st.session_state.user
if user is None:
    pages = [st.Page("pages/login.py", title="Connexion")]
else:
    if st.sidebar.button("Déconnexion"):
        st.session_state.user = None
        st.rerun()
    pages = [st.Page(f"pages/{p}.py") for p in PAGES[user[5]]]

st.navigation(pages).run()