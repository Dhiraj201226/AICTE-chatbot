<div align="center">
  <h1>🎓 Campus Assistant Chatbot</h1>
  <p><i>An interactive, rule-based virtual guide for university students.</i></p>

  [![Python Version](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
  [![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg)](https://streamlit.io/)
  [![AICTE](https://img.shields.io/badge/Assignment-Completed-brightgreen.svg)]()
</div>

<hr/>

## 📖 Overview

The **Campus Assistant Chatbot** is a lightning-fast, highly accurate web application built to help university students navigate their daily queries. Instead of relying on generative AI, it utilizes a robust **rule-based Natural Language Processing (NLP)** engine via regular expressions. This ensures that answers regarding administrative tasks, deadlines, and facilities are **100% factually correct**.

## ✨ Key Features

- ⚡ **Instant Responses**: No heavy models to load; the bot answers immediately.
- 🎯 **Rule-Based Accuracy**: Guaranteed factual responses for supported topics.
- 💬 **Stateful Conversations**: Maintains full chat history across the active session.
- 🛡️ **Graceful Fallbacks**: Smart error handling for unrecognized questions.
- 📱 **Modern UI**: Clean, mobile-friendly interface built with Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
| ---------- | ------- |
| **Python** | Core backend logic and string manipulation. |
| **Streamlit** | Frontend web framework for rendering the interactive chat UI. |
| **Regex (`re`)** | Intent recognition and pattern matching engine. |

## 🚀 Getting Started

Follow these steps to run the chatbot locally on your machine.

### Prerequisites
Make sure you have Python 3.8 or higher installed on your system.

### 1. Installation
Clone the repository and install the minimal dependencies required to run the app:
```bash
pip install -r requirements.txt
```

### 2. Run the Application
Launch the Streamlit web server:
```bash
streamlit run app.py
```
The application will automatically open in your default browser at `http://localhost:8501`.

## 📸 Screenshots

*(Add your screenshots here!)*

<div align="center">
  <img src="https://via.placeholder.com/800x400.png?text=Add+Your+Screenshot+Here" alt="Chatbot Interface">
</div>

## 🎓 Target Topics Supported
The bot is currently trained to assist with:
1. 📚 **Library**: Timings and locations.
2. 💰 **Tuition & Fees**: Payment deadlines and portals.
3. 🏠 **Hostels**: Accommodation procedures and contact info.
4. 🗺️ **Navigation**: Maps and administrative building details.

---
<div align="center">
  <i>Developed for the AICTE Chatbot Development Assignment</i>
</div>
