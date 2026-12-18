
import streamlit as st
from database import read

st.set_page_config(page_title="CINECLUB - Films", page_icon="🎬", layout="wide")

st.markdown("""
<style>
.stApp {
    background-color: #101014;
}
.movie-card {
    background-color: #202027;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #383840;
    margin-bottom: 15px;
}
.movie-title {
    color: #E50914;
    font-size: 23px;
    font-weight: bold;
}
.movie-info {
    color: #CCCCCC;
    font-size: 15px;
}
</style>
""", unsafe_allow_html=True)

st.title("🎬 Découvrez nos films")
st.write("Explorez notre sélection de films et choisissez votre prochaine séance.")

films = read("""
    SELECT f.titre, f.duree, f.annee, g.libelle, f.synopsis
    FROM film f
    LEFT JOIN genre g ON f.id_genre = g.id_genre
    ORDER BY f.titre
""")

if not films:
    st.info("Aucun film disponible.")

else:
    recherche = st.text_input("🔍 Rechercher un film", placeholder="Nom du film...")

    genres = sorted(set(f[3] for f in films if f[3]))

    choix_genre = st.selectbox(
        "🎭 Filtrer par genre",
        ["Tous les genres"] + genres
    )

    films_filtres = []

    for film in films:
        titre, duree, annee, genre, synopsis = film

        if recherche.lower() in titre.lower():
            if choix_genre == "Tous les genres" or genre == choix_genre:
                films_filtres.append(film)

    st.write(f"**{len(films_filtres)} film(s) trouvé(s)**")

    if not films_filtres:
        st.warning("Aucun film ne correspond à votre recherche.")

    else:
        for titre, duree, annee, genre, synopsis in films_filtres:

            with st.container(border=True):
                st.markdown(
                    f'<p class="movie-title">🎬 {titre}</p>',
                    unsafe_allow_html=True
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.write(f"⏱️ Durée : {duree} minutes")
                    st.write(f"📅 Année : {annee}")

                with col2:
                    st.write(f"🎭 Genre : {genre or 'Non précisé'}")

                if synopsis:
                    st.write("**Synopsis :**")
                    st.write(synopsis)
                else:
                    st.write("Aucune description disponible.")

