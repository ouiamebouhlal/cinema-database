import streamlit as st
from database import read, table, execute

st.title("Gestion des remboursements")

tab1, tab2 = st.tabs(["Ajouter", "Liste"])

with tab1:
    # cancelled tickets that were paid and not yet refunded
    rows = read("""
        SELECT t.id_ticket, c.nom, c.prenom, p.montant
        FROM ticket t
        JOIN client c ON t.id_client = c.id_client
        JOIN paiement p ON t.id_ticket = p.id_ticket
        WHERE t.statut = 'annule'
        AND NOT EXISTS (SELECT 1 FROM remboursement r WHERE r.id_ticket = t.id_ticket)
    """)

    if not rows:
        st.info("Aucun ticket à rembourser.")
    else:
        choix = {f"Ticket {i} - {n} {p} - {m} DH": (i, m) for i, n, p, m in rows}
        ticket = st.selectbox("Ticket", list(choix))
        motif = st.text_input("Motif")

        if st.button("Rembourser"):
            tid, montant = choix[ticket]
            execute("INSERT INTO remboursement (id_ticket, montant, motif) VALUES (%s, %s, %s)",
                    (tid, montant, motif))
            st.rerun()

with tab2:
    st.dataframe(table("""
        SELECT id_remboursement, id_ticket, montant, date_remboursement, motif
        FROM remboursement ORDER BY id_remboursement DESC
    """), hide_index=True)