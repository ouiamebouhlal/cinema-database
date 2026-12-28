import uuid

import streamlit as st
from supabase import create_client
from database import read, table, execute


def upload_poster(file):
    """Upload the image and return its public link."""
    try:
        cfg = st.secrets["supabase"]
        bucket = create_client(cfg["url"], cfg["key"]).storage.from_("movie-posters")
        name = f"{uuid.uuid4()}.{file.name.split('.')[-1]}"
        bucket.upload(name, file.getvalue(), {"content-type": file.type})
        return bucket.get_public_url(name)
    except Exception as e:
        st.error(f"Envoi de l'affiche impossible : {e}")


st.title("Gestion des films")

films = {f"{i} - {t}": i for i, t in read("SELECT id_film, titre FROM film ORDER BY id_film")}
genres = {g: i for i, g in read("SELECT id_genre, libelle FROM genre")}
types = ["jpg", "jpeg", "png"]

tab1, tab2, tab3, tab4 = st.tabs(["Liste", "Ajouter", "Affiche", "Supprimer"])

with tab1:
    st.dataframe(table("""
        SELECT f.id_film, f.titre, f.duree, f.annee, g.libelle AS genre
        FROM film f LEFT JOIN genre g ON f.id_genre = g.id_genre
        ORDER BY f.id_film
    """), hide_index=True)

with tab2, st.form("film"):
    titre = st.text_input("Titre")
    duree = st.number_input("Durée (minutes)", min_value=1)
    annee = st.number_input("Année", min_value=1900, max_value=2100)
    realisateur = st.text_input("Réalisateur")
    synopsis = st.text_area("Synopsis")
    age = st.number_input("Âge minimum", min_value=0)
    genre = st.selectbox("Genre", list(genres))
    poster = st.file_uploader("Affiche", type=types)

    if st.form_submit_button("Ajouter"):
        if not (titre and realisateur and genre):
            st.error("Remplissez les champs obligatoires.")
        else:
            url = upload_poster(poster) if poster else None
            if url or not poster:
                execute("""
                    INSERT INTO film (titre, duree, annee, realisateur, synopsis,
                                      age_min, id_genre, poster_url)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                """, (titre, duree, annee, realisateur, synopsis, age, genres[genre], url))
                st.rerun()

with tab3:
    film = st.selectbox("Film", list(films), key="f1")
    image = st.file_uploader("Nouvelle affiche", type=types)
    if st.button("Enregistrer") and film and image:
        url = upload_poster(image)
        if url:
            execute("UPDATE film SET poster_url=%s WHERE id_film=%s", (url, films[film]))
            st.success("Affiche enregistrée.")

with tab4:
    film = st.selectbox("Film", list(films), key="f2")
    st.warning("Supprime aussi ses séances, tickets, paiements et remboursements.")
    if st.checkbox("Je confirme") and st.button("Supprimer") and film:
        ids = """SELECT id_ticket FROM ticket t JOIN seance s ON t.id_seance = s.id_seance
                 WHERE s.id_film = %s"""
        execute(f"""
            DELETE FROM remboursement WHERE id_ticket IN ({ids});
            DELETE FROM paiement WHERE id_ticket IN ({ids});
            DELETE FROM ticket WHERE id_seance IN (SELECT id_seance FROM seance WHERE id_film = %s);
            DELETE FROM seance WHERE id_film = %s;
            DELETE FROM film WHERE id_film = %s
        """, (films[film],) * 5)
        st.rerun()