import streamlit as st
from database import execute

st.set_page_config(page_title="CINECLUB", page_icon="🎬")

if "user" not in st.session_state:
    st.session_state.user = None

# online reservation not paid after 10 minutes -> cancelled
execute("""
    UPDATE public.ticket SET statut='annule'
    WHERE statut='en_attente' AND date_expiration <= CURRENT_TIMESTAMP
""")

st.title("🎬 CINECLUB")

PAGES = {
    "client": [("films", "Films"), ("reservation", "Réserver"),
               ("tickets", "Mes tickets"), ("profile", "Mon profil")],
    "admin": [("dashboard", "Tableau de bord"), ("gestion_films", "Films"),
              ("gestion_seances", "Séances"), ("gestion_tarifs", "Tarifs"),
              ("gestion_salles", "Salles"), ("gestion_clients", "Clients"),
              ("gestion_reservations", "Réservations"),
              ("gestion_paiements", "Paiements"),
              ("gestion_remboursements", "Remboursements")],
}

if st.session_state.user is None:
    pages = [st.Page("pages/login.py", title="Connexion",
                     icon=":material/login:", default=True)]
else:
    if st.sidebar.button("Déconnexion"):
        st.session_state.user = None
        st.rerun()
    role = st.session_state.user[5]
    pages = [st.Page(f"pages/{f}.py", title=t) for f, t in PAGES[role]]

st.navigation(pages).run()
