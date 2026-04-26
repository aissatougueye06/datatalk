import streamlit as st
import pandas as pd
import plotly.express as px
from dotenv import load_dotenv
from agent import ask_claude

load_dotenv()

st.set_page_config(page_title="DataTalk", page_icon="💬", layout="wide")
st.title("💬 DataTalk")
st.caption("Chat with your data — powered by Claude")

# --- Upload CSV ---
uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.session_state["df"] = df

    st.success(f"✅ File loaded: **{uploaded_file.name}**")

    col1, col2, col3 = st.columns(3)
    col1.metric("Rows", df.shape[0])
    col2.metric("Columns", df.shape[1])
    col3.metric("Missing values", df.isnull().sum().sum())

    with st.expander("📊 Preview (first 5 rows)", expanded=True):
        st.dataframe(df.head(), use_container_width=True)

    with st.expander("🔍 Column types"):
        col_info = pd.DataFrame({
            "Column": df.columns,
            "Type": df.dtypes.values,
            "Non-null count": df.notnull().sum().values
        })
        st.dataframe(col_info, use_container_width=True)

    # --- Chat ---
    st.divider()
    st.subheader("💬 Ask a question about your data")

    if "history" not in st.session_state:
        st.session_state["history"] = []
    if "charts" not in st.session_state:
        st.session_state["charts"] = []

    # Affichage de l'historique
    for i, msg in enumerate(st.session_state["history"]):
        if msg["role"] == "user":
            st.markdown(f"**🧑 You:** {msg['content']}")
        else:
            st.markdown(f"**🤖 Claude:** {msg['content']}")
            # Afficher le graphique associé s'il existe
            if i < len(st.session_state["charts"]) and st.session_state["charts"][i]:
                chart = st.session_state["charts"][i]
                if chart["type"] == "bar":
                    fig = px.bar(x=chart["x"], y=chart["y"], title=chart["title"],
                                 labels={"x": "", "y": ""})
                elif chart["type"] == "line":
                    fig = px.line(x=chart["x"], y=chart["y"], title=chart["title"],
                                  labels={"x": "", "y": ""})
                st.plotly_chart(fig, use_container_width=True)

    # Input utilisateur
    question = st.chat_input("Ask anything about your data...")

    if question:
        with st.spinner("Claude is thinking..."):
            answer, chart = ask_claude(df, question, st.session_state["history"])

        st.session_state["history"].append({"role": "user", "content": question})
        st.session_state["history"].append({"role": "assistant", "content": answer})
        st.session_state["charts"].extend([None, chart])
        st.rerun()

else:
    st.info("👆 Start by uploading a CSV file to analyse it.")