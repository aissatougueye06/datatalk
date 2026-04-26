# 💬 DataTalk — Chat with your data

An AI-powered data analysis assistant built with Python, Streamlit, and Claude (Anthropic).  
Upload any CSV file and ask questions in natural language — DataTalk answers with insights and interactive charts.

## ✨ Features

- 📂 Upload any CSV file
- 📊 Automatic dataset overview (rows, columns, missing values)
- 💬 Chat interface powered by Claude AI
- 📈 Automatic chart generation (bar & line charts)
- 🧠 Conversation history across multiple questions

## 🖥️ Demo

![DataTalk demo](assets/demo.png)

## 🚀 Getting started

### Prerequisites
- Python 3.9+
- An [Anthropic API key](https://console.anthropic.com/)

### Installation

```bash
git clone https://github.com/YOUR_USERNAME/datatalk.git
cd datatalk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Configuration

Create a `.env` file at the root of the project:

ANTHROPIC_API_KEY=your_api_key_here

### Run the app

```bash
streamlit run app.py
```

## 🗂️ Project structure

datatalk/
├── app.py              # Streamlit interface
├── agent.py            # Claude API logic
├── requirements.txt    # Dependencies
├── .env                # API key (never committed)
└── README.md

## 🛠️ Tech stack

- [Streamlit](https://streamlit.io/) — UI framework
- [Anthropic Claude](https://www.anthropic.com/) — AI model
- [Pandas](https://pandas.pydata.org/) — Data manipulation
- [Plotly](https://plotly.com/) — Interactive charts

## 💡 Example questions

- *What are the top 5 products by sales?*
- *How have sales evolved over time?*
- *Which region generates the most profit?*
- *What is the average order value by category?*

## 📄 License

MIT