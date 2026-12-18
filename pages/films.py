import streamlit as st
from database import read

st.title("🎬 Nos films")

films = read("""
    SELECT f.titre, f.duree, f.annee, g.libelle
    FROM film f LEFT JOIN genre g ON f.id_genre = g.id_genre
""")

if not films:
    st.info("Aucun film disponible.")

for titre, duree, annee, genre in films:
    st.subheader(f"🎬 {titre}")
    st.write("Durée :", f"{duree} minutes")
    st.write("Année :", annee)
    st.write("Genre :", genre)
    st.divider()
