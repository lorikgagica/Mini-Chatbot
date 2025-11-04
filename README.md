# 🤖 Python Chatbot (Enhanced CLI Edition)

A friendly, colorful command-line chatbot in Python that remembers your name, cracks jokes, logs your conversation, and always greets you in style! Perfect for beginners and demos of interactive programming.

---

## ✨ Features

- **Conversation in the terminal** — interact like text messaging
- **Colorful chat output** (uses `colorama` for fun and clarity)
- **Timestamps** on every message (feels like real messaging!)
- **Smart responses**: greetings, jokes, gratitude, date/time, bot name, exit, help
- **Personalization**: remembers your name if you say “my name is ...”
- **Polite fallback** for unknown questions
- **Conversation logging**: everything saved to `chatbot_log.txt`
- **Clear exit**: type “exit” any time to end the chat

---

## 🚀 How to Run

1. **Install Python 3** (if not already)
2. **Install colorama for colors!**
    ```
    pip install colorama
    ```
3. **Save this as `chatbot.py`**
4. **Run in terminal:**
    ```
    python chatbot.py
    ```

---

## 🧑‍💻 Usage

- Start the chat, type anything!
- Try:  
  - “hello” — you’ll get a warm greeting  
  - “my name is Alice” — it remembers and greets you by name  
  - “joke” — hear a Python joke  
  - “date” or “time” — get the current date/time  
  - “help” — get usage instructions  
  - “bye” or “exit” — say goodbye politely

---

## 🗂️ How It Works

- `get_response()` intelligently handles known phrases and personal info
- All messages appear with colors and timestamps
- Every chat line is logged in `chatbot_log.txt` for memory or fun
- Easy for beginners to extend with new replies!

---

## 📄 License

MIT License — free for learning, teaching, and tinkering.

---

A clean, modern Python starter for building and playing with interactive AI chat—no setup required!
