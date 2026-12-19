import streamlit as st
from database import read, table, execute
from datetime import date

st.title("💸 Gestion des remboursements")

tab1, tab2 = st.tabs(["➕ Ajouter un remboursement", "📋 Liste"])

with tab1:
    tickets = read("""
        SELECT t.id_ticket, c.nom, c.prenom, p.montant
        FROM ticket t
        JOIN client c ON t.id_client = c.id_client
        JOIN paiement p ON t.id_ticket = p.id_ticket
        WHERE t.statut = 'annule'
        AND NOT EXISTS (SELECT 1 FROM remboursement r WHERE r.id_ticket = t.id_ticket)
    """)

    if not tickets:
        st.info("Aucun ticket annulé avec paiement à rembourser.")
    else:
        choix = {f"Ticket {t[0]} - {t[1]} {t[2]} - {t[3]} DH": t for t in tickets}
        ticket = st.selectbox("Ticket", list(choix))
        motif = st.text_input("Motif du remboursement")

        if st.button("Enregistrer le remboursement"):
            id_ticket, _, _, montant = choix[ticket]
            execute("""
                INSERT INTO remboursement (id_ticket, montant, date_remboursement, motif)
                VALUES (%s, %s, %s, %s)
            """, (id_ticket, montant, date.today(), motif))
            st.success("Remboursement enregistré !")
            st.rerun()

with tab2:
    remboursements = table("""
        SELECT id_remboursement, id_ticket, montant, date_remboursement, motif
        FROM remboursement ORDER BY id_remboursement DESC
    """)
    if remboursements.empty:
        st.info("Aucun remboursement enregistré.")
    else:
        st.dataframe(remboursements, hide_index=True)