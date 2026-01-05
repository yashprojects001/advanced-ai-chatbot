🧠 Advanced AI Chatbot with Long-Term Memory

An advanced AI chatbot built with FastAPI that supports short-term conversation context and long-term memory persistence using vector embeddings.
The chatbot can remember important user facts across conversations and retrieve them intelligently when relevant.

🚀 Features

🤖 LLM-powered chatbot

🧠 Short-term memory (conversation context)

🗃️ Long-term memory using vector embeddings

🔍 Semantic memory retrieval

⚡ FastAPI backend

🔐 Secure API key handling using .env

📦 Modular & scalable project structure

🏗️ Project Architecture
advanced_chatbot/
│
├── app/
│   ├── main.py          # FastAPI entry point
│   ├── llm.py           # LLM integration logic
│   ├── memory.py        # Short-term memory
│   ├── long_memory.py   # Long-term vector memory
│   └── utils.py         # Helper utilities
│
├── requirements.txt     # Dependencies
├── README.md            # Project documentation
└── .gitignore           # Ignored files

🧠 How Memory Works
Short-Term Memory

Maintains recent conversation history

Used to preserve context within a session

Long-Term Memory

Important user information is embedded and stored

Stored as vector embeddings

Retrieved using semantic similarity

Enables the chatbot to recall facts across sessions

Example:

User: I study Artificial Intelligence and Data Science
→ Saved in long-term memory

Later:
User: What do I study?
→ Retrieved from long-term memory

⚙️ Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/YOUR_USERNAME/advanced-ai-chatbot.git
cd advanced-ai-chatbot

2️⃣ Create virtual environment (optional but recommended)
python -m venv venv
venv\Scripts\activate   # Windows

3️⃣ Install dependencies
pip install -r requirements.txt

4️⃣ Create .env file
API_KEY=your_api_key_here


⚠️ Do NOT upload .env to GitHub

▶️ Running the Application
uvicorn app.main:app --reload


Open browser:

http://127.0.0.1:8000/docs


Use the /chat endpoint to interact with the chatbot.

🧪 Example API Call
POST /chat?user_input=Hello


Response:

{
  "reply": "Hello! How can I help you today?"
}

🔐 Security & Best Practices

.env is excluded via .gitignore

No API keys stored in repository

__pycache__, venv, and memory databases are ignored

Clean Git history and safe public repo

📈 Future Enhancements

📄 PDF / document-based RAG

🧠 Memory ranking & decay

🌐 Frontend UI (React / Streamlit)

☁️ Cloud deployment

👤 User authentication

📊 Memory visualization

👨‍💻 Author
Yash Pathrikar
AI & Data Science Student
Built as a hands-on deep learning & systems project
