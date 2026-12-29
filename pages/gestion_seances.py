import streamlit as st
from database import read, table, execute

st.title("Gestion des séances")

tab1, tab2 = st.tabs(["Liste", "Ajouter"])

with tab1:
    st.dataframe(table("""
        SELECT se.id_seance, f.titre AS film, sa.nom AS salle, se.date_seance,
               se.heure_seance, se.langue, se.statut,
               (SELECT COUNT(*) FROM ticket t
                WHERE t.id_seance = se.id_seance AND t.statut = 'valide') AS tickets_vendus
        FROM seance se
        JOIN film f ON se.id_film = f.id_film
        JOIN salle sa ON se.id_salle = sa.id_salle
        ORDER BY se.date_seance DESC, se.heure_seance DESC
    """), hide_index=True)
    films = {f"{i} - {t}": i for i, t in read("SELECT id_film, titre FROM film")}
    salles = {n: i for i, n in read("SELECT id_salle, nom FROM salle")}

with tab2, st.form("seance"):
    film = st.selectbox("Film", list(films))
    salle = st.selectbox("Salle", list(salles))
    jour = st.date_input("Date")
    heure = st.time_input("Heure")
    langue = st.selectbox("Langue", ["Francais", "Anglais"])

    if st.form_submit_button("Ajouter"):
        if not (film and salle):
            st.error("Ajoutez d'abord des films et des salles.")
        else:
            execute("""
                INSERT INTO seance (id_film, id_salle, date_seance, heure_seance, langue)
                VALUES (%s, %s, %s, %s, %s)
            """, (films[film], salles[salle], jour, heure, langue))
            st.rerun()
