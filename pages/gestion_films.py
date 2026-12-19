import streamlit as st
from database import read, table, execute

st.title("🎬 Gestion des films")

tab1, tab2 = st.tabs(["📋 Liste", "➕ Ajouter"])

with tab1:
    st.dataframe(table("""
        SELECT f.id_film, f.titre, f.duree, f.annee, g.libelle AS genre
        FROM film f LEFT JOIN genre g ON f.id_genre = g.id_genre
    """), hide_index=True)

with tab2:
    gd = {g[1]: g[0] for g in read("SELECT id_genre, libelle FROM genre")}
    if not gd:
        st.warning("Aucun genre disponible.")

    with st.form("film"):
        titre = st.text_input("Titre")
        duree = st.number_input("Durée (minutes)", min_value=1)
        annee = st.number_input("Année", min_value=1900, max_value=2100)
        realisateur = st.text_input("Réalisateur")
        synopsis = st.text_area("Synopsis")
        age = st.number_input("Âge minimum", min_value=0)
        genre = st.selectbox("Genre", list(gd))
        submit = st.form_submit_button("Ajouter le film")

    if submit:
        if not titre or not realisateur:
            st.error("Remplissez les champs obligatoires.")
        elif genre is None:
            st.error("Ajoutez d'abord un genre.")
        else:
            execute("""
                INSERT INTO film (titre, duree, annee, realisateur, synopsis, age_min, id_genre)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (titre, duree, annee, realisateur, synopsis, age, gd[genre]))
            st.success("Film ajouté !")
            st.rerun()