
import streamlit as st

st.set_page_config(page_title="Plateforme Audit Sécurité", layout="wide")

st.title("Plateforme d'Audit - Entreprise de Sécurité")

st.sidebar.title("Menu")
menu = st.sidebar.radio("Navigation", ["Accueil", "Uploader des documents", "Analyse"])

if menu == "Accueil":
    st.write("Bienvenue sur la plateforme d'audit.")
    st.write("Utilisez le menu à gauche pour naviguer.")
elif menu == "Uploader des documents":
    uploaded_files = st.file_uploader("Téléversez vos documents", accept_multiple_files=True)
    if uploaded_files:
        st.success(f"{len(uploaded_files)} fichier(s) importé(s).")
elif menu == "Analyse":
    st.write("Module d'analyse automatique à venir...")
