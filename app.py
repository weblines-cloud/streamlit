"""A small Streamlit app: settings come from environment variables set in the Weblines console."""
import os

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Weblines Streamlit", page_icon="📈", layout="wide")

greeting = os.getenv("GREETING", "Hello from Weblines")
st.title(greeting)
st.caption("Streamlit on Weblines Cloud. Edit app.py, push, and the app redeploys.")

# Persian text: Streamlit has no RTL mode, so wrap it in a dir="rtl" block.
st.markdown('<div dir="rtl">این اپ روی وب‌لاینز اجرا می‌شود.</div>', unsafe_allow_html=True)

left, right = st.columns([1, 3])
with left:
    days = st.slider("Days", 7, 90, 30)
    seed = st.number_input("Seed", value=42, step=1)


@st.cache_data
def sample(days: int, seed: int) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    index = pd.date_range(end=pd.Timestamp.today().normalize(), periods=days, freq="D")
    return pd.DataFrame(
        {"visits": rng.integers(80, 160, days).cumsum(), "signups": rng.integers(1, 12, days).cumsum()},
        index=index,
    )


data = sample(days, int(seed))
with right:
    st.line_chart(data)

uploaded = st.file_uploader("Or upload a CSV to preview it", type="csv")
if uploaded is not None:
    st.dataframe(pd.read_csv(uploaded), use_container_width=True)
