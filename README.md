# 🤖 Vertex AI Chatbot

> A trainable, rule-based chatbot with admin panel, analytics, and 500+ Q&A pairs. No LLM, no APIs – just pure Python logic.

**Live Demo:** [https://talha1256.pythonanywhere.com](https://talha1256.pythonanywhere.com)

---

## 📌 What is This?

Vertex AI is a **trainable chatbot** that you control. Unlike ChatGPT, it doesn't use AI or external APIs. Instead, you teach it exactly what to say via an admin panel, and it serves those answers to users instantly.

**Think of it as:** A smart FAQ system that never forgets and never makes up answers.

---

## ✨ Key Benefits

| Benefit | Why It Matters |
|---------|----------------|
| **💰 Free** | No API costs, no subscription fees |
| **🔒 Private** | Your data stays on your server |
| **🎯 Accurate** | No hallucinations – only what you teach |
| **⚡ Fast** | <1 second response time |
| **🎮 Full Control** | You decide every answer |
| **📱 Works Anywhere** | Mobile, tablet, desktop |
| **🔄 Easy Updates** | Add/delete knowledge anytime |

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python 3.x + Flask |
| Frontend | HTML, CSS, JavaScript |
| Storage | JSON (no database needed!) |
| Hosting | PythonAnywhere |

---


### File Breakdown

| File | Purpose |
|------|---------|
| **app.py** | Flask server. Routes users to pages, handles chat requests, manages admin login. |
| **bot.py** | Knowledge manager. Loads/saves Q&A, matches questions to answers, tracks analytics. |
| **knowledge.json** | Your bot's memory. Stores all Q&A pairs with categories. |
| **analytics.json** | Tracks which questions are asked most often. |
| **index.html** | The chat interface users see. Clean, modern, responsive. |
| **admin.html** | Your control panel. Add/delete Q&A, bulk import, view analytics. |
| **login.html** | Password-protected entry to admin panel. |
| **style.css** | Makes everything look beautiful (dark/light theme, animations). |
| **script.js** | Makes chat work smoothly (send messages, show typing, auto-scroll). |

---

## 🔐 Admin Panel

**URL:** `/admin`  
**Password:** `********`

### What You Can Do:
- ➕ Add Q&A pairs (single or bulk)
- 🗑️ Delete unwanted knowledge
- 📂 Organize by categories
- 🔍 Search through all Q&A
- 📊 See popular questions
- 📤 Export/Import knowledge

---

## 📸 Screenshots

### 1. User Panel (Public Chat)
<img width="954" height="412" alt="image" src="https://github.com/user-attachments/assets/1e6a0f4c-1dbf-44f0-9b8f-6af256c3f451" />


---

### 2. Admin Login Page
<img width="431" height="323" alt="image" src="https://github.com/user-attachments/assets/c7a59967-8009-4dd3-8315-69f81a74ba39" />


---

### 3. Admin Panel (Dashboard)
<img width="356" height="418" alt="image" src="https://github.com/user-attachments/assets/9e5f600b-6632-4aea-8cdf-b3db33811425" />

