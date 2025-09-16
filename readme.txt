# 📊 Financial Document Q&A System

This project is a **Streamlit web app** that allows users to upload financial documents (Excel or PDF) and ask questions about **Revenue, Expenses, and Profit** for specific years.  

It automatically extracts tabular data from financial statements and provides quick answers.

---

## 🚀 Features
- Upload financial statements in **Excel (`.xlsx`)** or **PDF (`.pdf`)** format  
- Extracts **Year, Revenue, Expenses, Profit** data  
- Ask natural language questions like:
  - *"What was the revenue in 2015?"*
  - *"Show me profit for all years"*
  - *"Expenses in 2020?"*  
- Instant Q&A powered by Python + Streamlit  

---

## 🛠️ Tech Stack
- [Python 3.x](https://www.python.org/)
- [Streamlit](https://streamlit.io/) – UI framework
- [Pandas](https://pandas.pydata.org/) – data handling
- [pdfplumber](https://github.com/jsvine/pdfplumber) – PDF table extraction
- [re](https://docs.python.org/3/library/re.html) – regex for parsing questions

---

## 📂 Project Structure


## ⚡ Installation & Usage

### 1. Clone the repo
```bash
git clone https://github.com/your-username/financial-qa.git
cd financial-qa



2. Create & activate virtual environment (optional but recommended)

python -m venv venv
venv\Scripts\activate 

3. Install dependencies

pip install -r requirements.txt

4.Run the app

streamlit run app.py


Example

Upload financials_2000_2025.pdf and ask:

What was the profit in 2012?


💡 Output:

The Profit in 2012 was 117080.
