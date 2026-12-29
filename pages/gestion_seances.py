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
    passees = """SELECT id_seance FROM seance
                 WHERE date_seance + heure_seance
                       < CURRENT_TIMESTAMP AT TIME ZONE 'Africa/Casablanca'"""
    nombre = read(f"SELECT COUNT(*) FROM ({passees}) AS p")[0][0]

    st.write(f"Séances passées : {nombre}")
    st.warning("Supprime aussi leurs tickets, paiements et remboursements.")

    if st.checkbox("Je confirme") and st.button("Supprimer les séances passées"):
        tickets = f"SELECT id_ticket FROM ticket WHERE id_seance IN ({passees})"
        execute(f"""
            DELETE FROM remboursement WHERE id_ticket IN ({tickets});
            DELETE FROM paiement WHERE id_ticket IN ({tickets});
            DELETE FROM ticket WHERE id_seance IN ({passees});
            DELETE FROM seance WHERE id_seance IN ({passees})
        """)
        st.rerun()
