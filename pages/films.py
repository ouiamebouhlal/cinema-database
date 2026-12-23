import streamlit as st
from database import read

st.title("Nos films")

films = read("""
    SELECT f.titre, f.duree, f.annee, g.libelle, f.poster_url
    FROM film f LEFT JOIN genre g ON f.id_genre = g.id_genre
""")

if not films:
    st.info("Aucun film disponible.")

for titre, duree, annee, genre, affiche in films:
    if affiche:
        st.image(affiche, width=200)
    st.subheader(titre)
    st.write(f"{duree} min | {annee} | {genre or '-'}")