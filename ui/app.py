import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/ask"

st.set_page_config(page_title="Agentic AI Scientific Assistant")

st.title("Agentic AI Scientific Assistant")

st.write("Ask chemistry, drug discovery, or prescription safety questions.")

if "history" not in st.session_state:
    st.session_state.history = []

query = st.text_input("Enter your question")

if st.button("Ask AI"):

    if query.strip() == "":
        st.warning("Please enter a question.")

    else:

        with st.spinner("Agents are analyzing..."):

            response = requests.post(API_URL, json={"query": query})

            if response.status_code == 200:

                data = response.json()

                result = {
                    "query": query,
                    "cra": data.get("cra_result"),
                    "ddra": data.get("ddra_result"),
                    "dpea": data.get("dpea_result")
                }

                st.session_state.history.append(result)

            else:
                st.error("API request failed")


st.subheader("Conversation History")

for item in reversed(st.session_state.history):

    st.markdown(f"### User Question\n{item['query']}")

    st.markdown("**CRA — Chemistry Research Agent**")
    st.write(item["cra"])

    st.markdown("**DDRA — Drug Discovery Agent**")
    st.write(item["ddra"])

    st.markdown("**DPEA — Prescription Evaluation Agent**")
    st.write(item["dpea"])

    st.markdown("---")