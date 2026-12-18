import streamlit as st
from database import read, execute

st.title("🎬 Gestion des séances")

fd = {f[1]: f[0] for f in read("SELECT id_film, titre FROM film")}
sd = {s[1]: s[0] for s in read("SELECT id_salle, nom FROM salle")}

with st.form("seance"):
    film = st.selectbox("Film", list(fd))
    salle = st.selectbox("Salle", list(sd))
    date_seance = st.date_input("Date de séance")
    heure_seance = st.time_input("Heure de séance")
    langue = st.selectbox("Langue", ["Francais", "Anglais"])
    submit = st.form_submit_button("Ajouter la séance")

if submit:
    if film is None or salle is None:
        st.error("Ajoutez d'abord des films et des salles.")
    else:
        execute("""
            INSERT INTO seance (id_film, id_salle, date_seance, heure_seance, langue)
            VALUES (%s, %s, %s, %s, %s)
        """, (fd[film], sd[salle], date_seance, heure_seance, langue))
        st.success("Séance ajoutée !")
        st.rerun()

st.subheader("Liste des séances")
st.dataframe(read("""
    SELECT se.id_seance, f.titre, sa.nom, se.date_seance,
           se.heure_seance, se.langue, se.statut
    FROM seance se
    JOIN film f ON se.id_film = f.id_film
    JOIN salle sa ON se.id_salle = sa.id_salle
    ORDER BY se.date_seance
"""))
