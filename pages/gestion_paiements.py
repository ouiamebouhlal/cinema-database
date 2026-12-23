import streamlit as st
from database import read, table, execute

st.title("Gestion des paiements")

tab1, tab2 = st.tabs(["Ajouter", "Liste"])

with tab1:
    # tickets waiting for payment
    rows = read("""
        SELECT t.id_ticket, c.nom, c.prenom, ta.prix
        FROM ticket t
        JOIN client c ON t.id_client = c.id_client
        JOIN tarif ta ON t.id_tarif = ta.id_tarif
        WHERE t.statut = 'en_attente'
        AND NOT EXISTS (SELECT 1 FROM paiement p WHERE p.id_ticket = t.id_ticket)
    """)

    if not rows:
        st.info("Aucun ticket en attente.")
    else:
        choix = {f"Ticket {i} - {n} {p} - {prix} DH": (i, prix) for i, n, p, prix in rows}
        ticket = st.selectbox("Ticket", list(choix))
        mode = st.selectbox("Mode", ["Espèces", "Carte bancaire", "QR Code"])

        if st.button("Enregistrer"):
            tid, montant = choix[ticket]
            execute("""
                UPDATE ticket SET statut='valide' WHERE id_ticket=%s;
                INSERT INTO paiement (id_ticket, montant, mode_paiement)
                VALUES (%s, %s, %s)
            """, (tid, tid, montant, mode))
            st.rerun()

with tab2:
    st.dataframe(table("""
        SELECT id_paiement, id_ticket, montant, mode_paiement, date_paiement, statut
        FROM paiement ORDER BY id_paiement DESC
    """), hide_index=True)