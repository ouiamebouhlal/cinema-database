import streamlit as st
from database import read

st.title("🎬 Nos films")

films = read("""
    SELECT f.titre, f.duree, f.annee, g.libelle, f.affiche
    FROM film f LEFT JOIN genre g ON f.id_genre = g.id_genre
""")

if not films:
    st.info("Aucun film disponible.")

cols = st.columns(2)
for i, (titre, duree, annee, genre, affiche) in enumerate(films):
    with cols[i % 2].container(border=True):
        if affiche:
            st.image(bytes(affiche), width=200)
        st.subheader(titre)
        st.write(f"⏱️ {duree} minutes")
        st.write(f"📅 {annee}")
        st.write(f"🎭 {genre}")