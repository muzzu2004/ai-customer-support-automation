# AI Customer Support Automation (Make.com + FastAPI + OpenAI)

🚀 AI-powered workflow automation system for real-time customer support using Make.com, FastAPI, and OpenAI.

---

## 🔄 Workflow Architecture

1. Webhook (Make.com) receives incoming query
2. Sends request to FastAPI backend (via ngrok)
3. FastAPI processes query using OpenAI API
4. Response returned to Make.com
5. Further actions can be triggered (email, CRM, etc.)

---

## 🛠 Tech Stack

* FastAPI (Backend API)
* OpenAI API (LLM processing)
* Make.com (Workflow automation)
* ngrok (Public API exposure)
* Python

---

## ▶️ How It Works

* Trigger webhook with a query
* Workflow processes request automatically
* AI generates structured response

---

## 📌 Sample Input

```json
{
  "query": "I was charged twice"
}
```

## 📌 Sample Output

```json
{
  "query": "I was charged twice",
  "response": "AI-generated response explaining billing issue"
}
```

---

## 💡 Key Features

* Real-time webhook-based automation
* AI-powered response generation
* API integration with external services
* Scalable workflow design

---

## 🧠 Use Case

Automating customer support workflows to reduce manual effort and improve response time.

---

## 🔗 Note

This project was tested using ngrok for local deployment. It can be deployed to cloud platforms like AWS or Render for production use.
