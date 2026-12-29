
import streamlit as st
from database import read

st.title("Nos films")

films = read("""
    SELECT f.titre, f.duree, f.annee, g.libelle, f.poster_url
    FROM film f LEFT JOIN genre g ON f.id_genre = g.id_genre
""")

if not films:
    st.info("Aucun film disponible.")

colonnes = st.columns(3)

for i, (titre, duree, annee, genre, affiche) in enumerate(films):
    with colonnes[i % 3]:
        if affiche:
            st.image(affiche)
        st.subheader(titre)
        st.write(f"{duree} min | {annee} | {genre or '-'}")
        if st.button("Réserver", key=i):
            st.switch_page("pages/reservation.py")
