import streamlit as st
from database import read, table, execute

st.title("Gestion des séances")

tab1, tab2, tab3 = st.tabs(["Liste", "Ajouter", "Supprimer"])

with tab1:
    st.dataframe(table("""
        SELECT se.id_seance, f.titre AS film, sa.nom AS salle, se.date_seance,
               se.heure_seance, se.langue, se.statut
        FROM seance se
        JOIN film f ON se.id_film = f.id_film
        JOIN salle sa ON se.id_salle = sa.id_salle
        ORDER BY se.date_seance, se.heure_seance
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
with tab3:
    seances = {
        f"{i} - {t} - {d} - {h:%H:%M}": i
        for i, t, d, h in read("""
            SELECT s.id_seance, f.titre, s.date_seance, s.heure_seance
            FROM seance s JOIN film f ON s.id_film = f.id_film
            ORDER BY s.date_seance, s.heure_seance
        """)
    }

    if not seances:
        st.info("Aucune séance.")
    else:
        choix = st.selectbox("Séance", list(seances))
        sid = seances[choix]
        st.warning("Supprime aussi ses tickets, paiements et remboursements.")

        if st.checkbox("Je confirme", key=f"conf{sid}") and st.button("Supprimer"):
            tickets = "SELECT id_ticket FROM ticket WHERE id_seance = %s"
            execute(f"""
                DELETE FROM remboursement WHERE id_ticket IN ({tickets});
                DELETE FROM paiement WHERE id_ticket IN ({tickets});
                DELETE FROM ticket WHERE id_seance = %s;
                DELETE FROM seance WHERE id_seance = %s
            """, (sid,) * 4)
            st.rerun()