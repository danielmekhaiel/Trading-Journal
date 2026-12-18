import pandas as pd
import streamlit as st

# FadeawayFlow Trading Log & Calendar P&L (Nov–Dec 2026)
SHEET_ID = "1tlPfCUGRrnvPPEFQ2WvTe1qyn1TPC8Ldt6D4t9Qt1SY"
CSV_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv"


def init_db():
  """No-op kept for compatibility with app.py."""
  pass


@st.cache_data(ttl=60)
def load_trades() -> pd.DataFrame:
  """Pulls live trade rows from Google Sheets and refreshes every 60 seconds."""
  try:
    df = pd.read_csv(CSV_URL)
    df.columns = [str(c).strip() for c in df.columns]
    return df
  except Exception as e:
    st.error(f"Could not read FadeawayFlow Google Sheet: {e}")
    return pd.DataFrame()
