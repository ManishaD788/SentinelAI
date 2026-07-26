# 🛡️ Sentinel AI

An AI-powered cybersecurity platform that detects **Prompt Injection attacks** and **Phishing URLs** using AI and rule-based analysis. The platform provides risk assessment, confidence scores, detailed explanations, and security recommendations through an interactive React frontend and FastAPI backend.

---

## 🚀 Features

- 🔐 Prompt Injection Detection
- 🎣 Phishing URL Detection
- 🤖 AI-powered Analysis (Hugging Face)
- 📊 Risk Assessment (Low / Medium / High)
- 📈 Confidence Score
- 💡 Security Recommendations
- ⚡ FastAPI REST APIs
- 🎨 Modern React + Vite Frontend
- 🔄 Real-time API Integration

---

## 🛠️ Tech Stack

### Frontend
- React.js
- Vite
- CSS3

### Backend
- Python
- FastAPI
- Pydantic

### AI & Security
- Hugging Face Transformers
- Rule-based Detection

### Tools
- Git
- GitHub
- VS Code

---

## 📂 Project Structure

```text
Sentinel-AI
│
├── Backend
│   ├── models
│   ├── routes
│   ├── services
│   ├── utils
│   ├── app.py
│   └── requirements.txt
│
├── frontend
│   ├── src
│   ├── public
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## ✨ Modules

### 🛡️ Prompt Injection Detector

Detects malicious prompts such as:

- Ignore previous instructions
- Reveal system prompt
- Jailbreak attempts
- Developer mode attacks

Returns:

- Attack Type
- Risk Level
- Confidence Score
- Reasons
- Recommendation

---

### 🎣 Phishing URL Detector

Analyzes URLs for phishing indicators such as:

- Suspicious keywords
- IP address usage
- Long URLs
- Fake login pages

Returns:

- Attack Type
- Risk Level
- Confidence Score
- Recommendation
- Detailed Reasons

---

## 📸 Screenshots

> Screenshots will be added here.

- Home Page
- Prompt Injection Detector
- Phishing URL Detector
- Analysis Result

---

## 👩‍💻 My Contributions

- Developed the complete React frontend.
- Designed Prompt Injection Detection interface.
- Designed Phishing URL Detection interface.
- Integrated frontend with FastAPI backend APIs.
- Improved UI/UX with modern result cards.
- Tested complete frontend-backend integration.
- Resolved Git merge conflicts and integrated frontend into the main branch.

---

## 🚀 Future Improvements

- User Authentication
- Threat History Dashboard
- Dark/Light Theme
- Real-time Threat Intelligence
- Email Phishing Detection
- AI Chat Security Assistant

---

## 📄 License

This project is intended for educational and portfolio purposes.
