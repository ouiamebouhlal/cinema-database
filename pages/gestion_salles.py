import streamlit as st
from database import table, execute

st.title("Gestion des salles")

tab1, tab2 = st.tabs(["Liste", "Ajouter"])

with tab1:
    st.dataframe(table("SELECT id_salle, nom, capacite, type FROM salle ORDER BY id_salle"),
                 hide_index=True)

with tab2, st.form("salle"):
    nom = st.text_input("Nom de la salle")
    capacite = st.number_input("Capacité", min_value=1, max_value=260)
    type_salle = st.selectbox("Type", ["Standard", "VIP", "IMAX"])

    if st.form_submit_button("Ajouter"):
        if not nom:
            st.error("Entrez le nom de la salle.")
        else:
            # create the room and its seats (rows of 10: A, B, C...)
            execute("""
                WITH s AS (
                    INSERT INTO salle (nom, capacite, type) VALUES (%s, %s, %s)
                    RETURNING id_salle, capacite, type
                )
                INSERT INTO siege (id_salle, rangee, numero, type)
                SELECT id_salle, CHR(65 + (n - 1) / 10), (n - 1) %% 10 + 1,
                       CASE WHEN type = 'VIP' THEN 'VIP' ELSE 'Standard' END
                FROM s, GENERATE_SERIES(1, s.capacite) AS n
            """, (nom, capacite, type_salle))
            st.rerun()