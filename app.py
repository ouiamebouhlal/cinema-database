import streamlit as st
from database import execute

st.set_page_config(page_title="CINECLUB", page_icon="🎬")

if "user" not in st.session_state:
    st.session_state.user = None

# online reservation not paid after 10 minutes -> cancelled
execute("""
    UPDATE ticket SET statut='annule'
    WHERE statut='en_attente' AND date_expiration <= CURRENT_TIMESTAMP
""")

st.title("🎬 CINECLUB")

PAGES = {
    "client": [("films", "Films", "🎬"), ("reservation", "Réserver", "🎟️"),
               ("tickets", "Mes tickets", "🧾"), ("profile", "Mon profil", "👤")],
    "admin": [("dashboard", "Tableau de bord", "📊"), ("gestion_films", "Films", "🎬"),
              ("gestion_seances", "Séances", "🕒"), ("gestion_tarifs", "Tarifs", "💰"),
              ("gestion_salles", "Salles", "🏢"), ("gestion_clients", "Clients", "👥"),
              ("gestion_reservations", "Réservations", "🎟️"),
              ("gestion_paiements", "Paiements", "💳"),
              ("gestion_remboursements", "Remboursements", "💸")],
}

if st.session_state.user is None:
    pages = [st.Page("pages/login.py", title="Connexion", icon="🔑", default=True)]
else:
    prenom, role = st.session_state.user[2], st.session_state.user[5]
    st.sidebar.write(f"👤 {prenom} ({role})")
    if st.sidebar.button("Déconnexion"):
        st.session_state.user = None
        st.rerun()
    pages = [st.Page(f"pages/{f}.py", title=t, icon=i) for f, t, i in PAGES[role]]

st.navigation(pages).run()