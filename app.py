import streamlit as st
import pandas as pd
import os

# إعداد الصفحة
st.set_page_config(page_title="Gestion Pro", layout="centered")
st.title("📊 Gestionnaire Professionnel")

# تحميل البيانات
if not os.path.exists("data.csv"):
    df = pd.DataFrame(columns=["Produit", "Prix", "Stock"])
    df.to_csv("data.csv", index=False)
df = pd.read_csv("data.csv")

# القائمة الجانبية للتنقل
menu = st.sidebar.selectbox("Menu", ["Stock", "Vente", "Rapport"])

if menu == "Stock":
    st.subheader("Gestion du Stock")
    nom = st.text_input("Nom Produit")
    prix = st.number_input("Prix")
    stock = st.number_input("Quantité")
    if st.button("Ajouter"):
        new_row = pd.DataFrame({"Produit": [nom], "Prix": [prix], "Stock": [stock]})
        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv("data.csv", index=False)
        st.success("Produit ajouté !")

elif menu == "Vente":
    st.subheader("Enregistrer une Vente")
    prod = st.selectbox("Choisir Produit", df["Produit"].unique())
    qte = st.number_input("Qté Vendue", min_value=1)
    if st.button("Valider"):
        df.loc[df["Produit"] == prod, "Stock"] -= qte
        df.to_csv("data.csv", index=False)
        st.success("Vente effectuée !")

elif menu == "Rapport":
    st.subheader("Rapport Stock")
    st.table(df)
