import streamlit as st
from database import read, execute
from datetime import date

st.title("💳 Gestion des paiements")

st.subheader("Ajouter un paiement")

# tickets waiting for payment (cash at the cashier)
tickets = read("""
    SELECT t.id_ticket, c.nom, c.prenom, ta.prix
    FROM ticket t
    JOIN client c ON t.id_client = c.id_client
    JOIN tarif ta ON t.id_tarif = ta.id_tarif
    WHERE t.statut = 'en_attente'
    AND NOT EXISTS (SELECT 1 FROM paiement p WHERE p.id_ticket = t.id_ticket)
""")

if tickets:
    choix = {f"Ticket {t[0]} - {t[1]} {t[2]} - {t[3]} DH": t for t in tickets}
    ticket = st.selectbox("Ticket", list(choix))
    mode = st.selectbox("Mode de paiement", ["Espèces", "Carte bancaire", "QR Code"])

    if st.button("Enregistrer le paiement"):
        id_ticket, _, _, montant = choix[ticket]
        execute("""
            UPDATE ticket SET statut='valide' WHERE id_ticket=%s;
            INSERT INTO paiement
            (id_ticket, montant, mode_paiement, date_paiement, statut)
            VALUES (%s, %s, %s, %s, 'effectue')
        """, (id_ticket, id_ticket, montant, mode, date.today()))
        st.success("Paiement enregistré !")
        st.rerun()
else:
    st.info("Aucun ticket en attente de paiement.")

st.subheader("Liste des paiements")

paiements = read("""
    SELECT id_paiement, id_ticket, montant, mode_paiement, date_paiement, statut
    FROM paiement ORDER BY id_paiement DESC
""")

if paiements:
    st.dataframe(paiements)
else:
    st.info("Aucun paiement enregistré.")
