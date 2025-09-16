#!/usr/bin/env python
# coding: utf-8

# In[1]:


import streamlit as st
import pandas as pd
import pdfplumber
import re

# --- Functions ---
def load_excel(file):
    return pd.read_excel(file)

def load_pdf(file):
    rows = []
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            table = page.extract_table()
            if table:
                rows.extend(table[1:])  # skip header row
    df = pd.DataFrame(rows, columns=["Year", "Revenue", "Expenses", "Profit"])
    df[["Year","Revenue","Expenses","Profit"]] = df[["Year","Revenue","Expenses","Profit"]].astype(int)
    return df

def answer_question(question: str, df):
    question = question.lower()
    if "revenue" in question:
        metric = "Revenue"
    elif "profit" in question:
        metric = "Profit"
    elif "expenses" in question or "expense" in question:
        metric = "Expenses"
    else:
        return "I couldn't identify the metric (Revenue, Profit, or Expenses)."

    year_match = re.search(r"\b(20\d{2}|19\d{2})\b", question)
    if year_match:
        year = int(year_match.group(0))
        if year in df["Year"].values:
            value = df.loc[df["Year"] == year, metric].values[0]
            return f"The {metric} in {year} was {value}."
        else:
            return f"Sorry, I don’t have data for {year}."
    else:
        return f"Here are all {metric} values:\n{df[['Year', metric]].to_string(index=False)}"

# --- Streamlit App ---
st.title("📊 Financial Document Q&A System")

uploaded_file = st.file_uploader("Upload Financial Document", type=["xlsx", "pdf"])
df = None

if uploaded_file:
    if uploaded_file.name.endswith(".xlsx"):
        df = load_excel(uploaded_file)
    elif uploaded_file.name.endswith(".pdf"):
        df = load_pdf(uploaded_file)
    st.success("File uploaded and processed successfully!")

if df is not None:
    question = st.text_input("Ask a question about the financial data:")
    if st.button("Get Answer"):
        answer = answer_question(question, df)
        st.write(answer)


# In[ ]:




