from io import BytesIO

import qrcode
import streamlit as st
from database import read, execute

st.title("Mes tickets")
uid = st.session_state.user[0]

tickets = read("""
    SELECT t.id_ticket, f.titre, s.date_seance, s.heure_seance, t.statut,
           ta.prix, p.id_paiement, t.date_expiration,
           s.date_seance >= CURRENT_DATE
    FROM ticket t
    JOIN seance s ON t.id_seance = s.id_seance
    JOIN film f ON s.id_film = f.id_film
    JOIN tarif ta ON t.id_tarif = ta.id_tarif
    LEFT JOIN paiement p ON p.id_ticket = t.id_ticket
    WHERE t.id_client = %s AND t.statut != 'annule'
    ORDER BY t.id_ticket DESC
""", (uid,))

if not tickets:
    st.info("Aucune réservation.")

for tid, titre, jour, heure, statut, prix, paye, expiration, actif in tickets:
    st.subheader(titre)
    st.write(f"Ticket {tid} | {jour} {heure:%H:%M} | {prix} DH | {statut}")

    if not actif:
        continue

    if paye:
        st.success("Payé.")
    elif expiration is None:
        st.info("Payez à la caisse.")
    else:
        st.warning(f"Payez avant {expiration:%H:%M}.")
        if st.button("Payer par QR Code", key=f"payer{tid}"):
            st.session_state.qr = tid

        if st.session_state.get("qr") == tid:
            image = BytesIO()
            qrcode.make(f"CINECLUB|Ticket:{tid}|{prix} DH").save(image, format="PNG")
            st.image(image.getvalue(), width=220)
            st.caption("Paiement de démonstration.")

            if st.button("Confirmer le paiement", key=f"ok{tid}"):
                execute("""
                    WITH t AS (
                        UPDATE ticket SET statut='valide'
                        WHERE id_ticket=%s AND statut='en_attente'
                        RETURNING id_ticket
                    )
                    INSERT INTO paiement (id_ticket, montant, mode_paiement)
                    SELECT id_ticket, %s, 'QR Code' FROM t
                """, (tid, prix))
                st.rerun()

    if st.button("Annuler", key=f"annuler{tid}"):
        execute("UPDATE ticket SET statut='annule' WHERE id_ticket=%s", (tid,))
        st.rerun()