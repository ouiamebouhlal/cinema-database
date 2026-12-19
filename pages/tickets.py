import streamlit as st
import qrcode
from io import BytesIO
from datetime import date
from database import read, execute

st.title("🧾 Mes tickets")
uid = st.session_state.user[0]

STATUTS = {"en_attente": "🟡 En attente", "valide": "🟢 Valide", "annule": "🔴 Annulé"}


def generate_qr(ticket_id, amount):
    image = BytesIO()
    qrcode.make(f"CINECLUB|Ticket:{ticket_id}|Amount:{amount} DH").save(image, format="PNG")
    return image.getvalue()


tickets = read("""
    SELECT t.id_ticket, f.titre, s.date_seance, s.heure_seance,
           t.statut, ta.prix, p.id_paiement, t.date_expiration
    FROM ticket t
    JOIN seance s ON t.id_seance = s.id_seance
    JOIN film f ON s.id_film = f.id_film
    JOIN tarif ta ON t.id_tarif = ta.id_tarif
    LEFT JOIN paiement p ON p.id_ticket = t.id_ticket
    WHERE t.id_client = %s AND t.statut != 'annule'
    ORDER BY t.id_ticket DESC
""", (uid,))

if not tickets:
    st.info("Vous n'avez aucune réservation.")

for tid, titre, jour, heure, statut, prix, paye, expiration in tickets:

    with st.container(border=True):

        st.subheader(f"🎟️ {titre}")
        col1, col2, col3 = st.columns(3)
        col1.write(f"📅 {jour}")
        col2.write(f"🕒 {heure}")
        col3.write(f"💰 {prix} DH")
        st.write(f"Ticket N° {tid} - {STATUTS.get(statut, statut)}")

        if statut in ("en_attente", "valide") and jour >= date.today():

            if paye:
                st.success("Paiement déjà effectué.")

            elif expiration is None:
                st.info("Payez à la caisse du cinéma.")

            else:
                st.warning(f"Payez avant {expiration:%H:%M}, sinon la réservation sera annulée.")

                if st.button("Payer par QR Code", key=f"payer_{tid}"):
                    st.session_state.qr_ticket = tid
                    st.rerun()

                if st.session_state.get("qr_ticket") == tid:
                    st.write("Scannez ce QR code avec votre téléphone :")
                    st.image(generate_qr(tid, prix), width=220)
                    st.info("Paiement de démonstration, sans transfert bancaire.")

                    if st.button("Confirmer le paiement", key=f"confirm_{tid}"):
                        execute("""
                            UPDATE ticket SET statut='valide' WHERE id_ticket=%s;
                            INSERT INTO paiement
                            (id_ticket, montant, mode_paiement, date_paiement, statut)
                            VALUES (%s, %s, 'QR Code', %s, 'paye')
                        """, (tid, tid, prix, date.today()))
                        del st.session_state.qr_ticket
                        st.success("Paiement confirmé !")
                        st.rerun()

            if st.button("Annuler réservation", key=f"annuler_{tid}"):
                execute("UPDATE ticket SET statut='annule' WHERE id_ticket=%s AND id_client=%s",
                        (tid, uid))
                st.success("Réservation annulée.")
                st.rerun()

        else:
            st.info("Cette réservation ne peut plus être annulée.")