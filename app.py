import streamlit as st
import sqlite3
import pandas as pd

st.set_page_config(page_title="AI Financial Commentary", layout="wide")

st.title("📊 AI Financial Commentary Dashboard")
st.subheader("US Medical Instruments Company – Q1 2026")

# Connect to database
conn = sqlite3.connect("medical_financials.db")

# Fetch latest commentary
df = pd.read_sql("""
    SELECT * FROM commentary_output
    ORDER BY generated_at DESC
    LIMIT 1
""", conn)

conn.close()

if not df.empty:
    st.markdown("### 🧠 Latest AI Commentary")
    st.write(df["commentary"].iloc[0])
else:
    st.warning("No commentary found. Run commentary_generator.py first.")