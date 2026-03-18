import os
import sqlite3
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

from utils.context import DASHBOARD_CONTEXT

# ── API Key: works both locally (.env) and on Streamlit Cloud (secrets) ──────
def get_api_key():
    try:
        return st.secrets["GROQ_API_KEY"]
    except:
        load_dotenv()
        return os.getenv("GROQ_API_KEY")

# Initialize Groq client
client = Groq(api_key=get_api_key())

def get_data_context():
    """
    Fetches context from the database to inform the chatbot.
    """
    db_paths = ["database.db", os.path.join("utils", "users.db")]
    
    context = ""
    for path in db_paths:
        if os.path.exists(path):
            try:
                conn = sqlite3.connect(path)
                cursor = conn.cursor()
                # Get table names
                cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
                tables = [t[0] for t in cursor.fetchall() if not t[0].startswith('sqlite_')]
                
                if tables:
                    context += f"Database {os.path.basename(path)} contains these tables:\n"
                    for table in tables:
                        # Get column information for each table
                        cursor.execute(f"PRAGMA table_info({table});")
                        columns = [col[1] for col in cursor.fetchall()]
                        context += f"- {table}: Columns ({', '.join(columns)})\n"
                        
                        # Add a quick sample if it's a data table
                        if table.lower() in ["gini_index", "poverty_data", "unemployment", "dashboards"]:
                            try:
                                cursor.execute(f"SELECT * FROM {table} LIMIT 3;")
                                rows = cursor.fetchall()
                                if rows:
                                    context += f"  Sample Data: {str(rows)}\n"
                            except:
                                pass
                conn.close()
            except Exception as e:
                context += f"Error reading {path}: {str(e)}\n"
    
    if not context:
        return "No database found or accessible. DataSphere is currently focusing on Poverty, Unemployment, and Gini Index analysis."
    return context

def get_chat_response(user_input, chat_history=[], page_context="unknown"):
    """
    Gets a response from the Groq model, including database context and chat history.
    """
    data_context = get_data_context()
    
    messages = [
        {
            "role": "system",
            "content": f"{DASHBOARD_CONTEXT}\n\n### USER'S CURRENT PAGE:\nThe user is currently viewing the '{page_context}' page. Provide tailored advice if relevant.\n\n### LIVE DATABASE CONTEXT:\n{data_context}"
        }
    ]
    
    # Add history
    for chat in chat_history:
        messages.append({"role": "user", "content": chat["user"]})
        bot_msg = chat["bot"]
        if "typing-dots" not in bot_msg:
            messages.append({"role": "assistant", "content": bot_msg})
    
    # Add current input
    messages.append({"role": "user", "content": user_input})
    
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.6,
            max_tokens=800
        )
        return response.choices[0].message.content
    except Exception as e:
        if "api_key" in str(e).lower():
            return "⚠️ GROQ API Key missing or invalid. Please check your .env file or Streamlit secrets."
        return f"⚠️ Service interruption: {str(e)}"