# CISCE Explorer AI

An intelligent, chat-based web application that answers queries by searching and retrieving information exclusively from the official [Council for the Indian School Certificate Examinations (CISCE)](https://cisce.org) website. 

Built with **Streamlit**, **LangChain**, and **Google Gemini AI**.

## 🚀 Features

*   **Strict Scope**: Ensures accuracy and prevents hallucinations by restricting data extraction *only* to `site:cisce.org` using DuckDuckGo search.
*   **Conversational Interface**: Modern, intuitive chat interface.
*   **Transparent Sources**: Allows the user to view the exact snippets and URLs retrieved from the website before the AI generates an answer.
*   **Easy Deployment**: Fully compatible with Streamlit Community Cloud and effortlessly deployable via GitHub.

## 🛠️ Installation & Local Setup

1. **Clone or Download the Repository**
2. **Navigate to the directory**:
   ```bash
   cd cisce_chatbot
   ```
3. **Install Dependencies**:
   It is recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```
4. **Run the Application**:
   ```bash
   streamlit run app.py
   ```
5. **Add API Key**: 
   When the app opens in your browser, enter your [Google Gemini API Key](https://aistudio.google.com/app/apikey) in the sidebar to start chatting.

## ☁️ Deploying to Streamlit Community Cloud

This project is perfectly structured for immediate deployment:

1. Create a new repository on your **GitHub** account and upload these files (`app.py`, `requirements.txt`, `README.md`).
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/).
3. Log in with your GitHub account.
4. Click **New app**.
5. Select your repository, set the branch to `main` (or `master`), and set the **Main file path** to `app.py`.
6. Click **Deploy!**

Your CISCE restricted AI Chatbot will be live and accessible via a public URL in a few minutes.
