import streamlit as st
from database import read


def count(sql):
    return read(sql)[0][0]


st.title("📊 Tableau de bord")

col1, col2 = st.columns(2)
col1.metric("🎬 Films", count("SELECT COUNT(*) FROM film"))
col2.metric("👥 Clients", count("SELECT COUNT(*) FROM client WHERE role = 'client'"))

col3, col4 = st.columns(2)
col3.metric("🎟️ Réservations", count("SELECT COUNT(*) FROM ticket"))
col4.metric("💳 Paiements", count("SELECT COUNT(*) FROM paiement"))
