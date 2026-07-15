# 🧠 CRM AI HCP

An AI-powered Customer Relationship Management (CRM) application for Healthcare Professionals (HCPs). This project enables pharmaceutical sales representatives to efficiently manage HCPs, products, and interactions using a conversational AI assistant built with LangGraph and Groq LLM.

---

## 🚀 Features

### 👨‍⚕️ HCP Management
- Create, update, delete, and search Healthcare Professionals
- Search by name, specialty, city, or hospital
- Pagination and filtering support

### 💊 Product Management
- Create and manage pharmaceutical products
- Search products by name, brand, or category

### 🤖 AI Assistant
- Natural language interaction logging
- AI-powered HCP search
- AI-powered product search
- Automatic form filling
- Edit interaction before submission
- Validate interaction data
- Submit interaction directly from AI
- Clear interaction form

### 📝 Interaction Management
- Record meetings, visits, calls, and emails
- Track HCP sentiment
- Follow-up scheduling
- Notes and discussion topics
- Materials/Brochures shared

### 🔐 Authentication
- JWT-based authentication
- Secure API endpoints
- Role-based access (Ready for extension)

---

# 🏗️ Architecture

```
                +---------------------+
                |     React + MUI     |
                |  AI Chat Interface  |
                +----------+----------+
                           |
                           |
                    REST API (FastAPI)
                           |
        +------------------+------------------+
        |                                     |
        |                                     |
+-------v--------+                   +---------v---------+
| CRM Services   |                   | LangGraph Agent   |
|                |                   |                   |
| HCP Service    |                   | Chatbot Node      |
| Product        |                   | Tool Node         |
| Interaction    |                   | Routing           |
+-------+--------+                   +---------+---------+
        |                                      |
        +------------------+-------------------+
                           |
                     CRM AI Tools
                           |
      -------------------------------------------------
      |             |             |                    |
 Search HCP   Search Product  Log Interaction   Submit Interaction
                           |
                       MySQL Database
```

---

# 🧰 Tech Stack

## Frontend

- React 19
- TypeScript
- Material UI (MUI)
- React Hook Form
- React Query (TanStack Query)
- Axios
- React Router
- React Toastify

## Backend

- FastAPI
- SQLAlchemy
- Pydantic
- MySQL
- Alembic
- JWT Authentication

## AI Stack

- LangChain
- LangGraph
- Groq API
- Llama 3.3 70B Versatile
- Tool Calling
- AI Agent Workflow

---

# 📂 Project Structure

```
crm-ai-hcp/

│
├── backend/
│   ├── app/
│   │
│   ├── ai/
│   │   ├── agent/
│   │   ├── tools/
│   │   ├── services/
│   │   └── prompts.py
│   │
│   ├── api/
│   ├── models/
│   ├── repositories/
│   ├── services/
│   ├── schemas/
│   ├── database/
│   └── main.py
│
├── frontend/
│   ├── src/
│   │
│   ├── components/
│   ├── pages/
│   ├── hooks/
│   ├── context/
│   ├── services/
│   ├── types/
│   └── utils/
│
├── README.md
└── .gitignore
```

---

# 🤖 AI Workflow

The AI assistant understands natural language and automatically calls the appropriate CRM tools.

### Available AI Tools

- Search HCP
- Search Product
- Log Interaction
- Edit Interaction
- Validate Data
- Submit Interaction
- Clear Form

### Example

User:

```
Today I met Rahul Sharma.
We discussed CardioX.
The doctor was positive.
I shared brochures.
```

AI automatically:

- Finds Rahul Sharma
- Identifies interaction type
- Fills discussion notes
- Detects sentiment
- Records brochure sharing
- Auto-fills current date and time
- Updates the interaction form

---

# 🗄️ Database

Main entities:

- Users
- HCPs
- Products
- Interactions

Relationships:

```
User
 │
 └────── Interaction
               │
               │
               └──────── HCP

Product
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/crm-ai-hcp.git
cd crm-ai-hcp
```

---

## Backend Setup

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend runs on:

```
http://localhost:8000
```

Swagger:

```
http://localhost:8000/docs
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs on:

```
http://localhost:5173
```

---

# 🔑 Environment Variables

Backend `.env`

```env
DATABASE_URL=mysql+pymysql://username:password@localhost/crm_ai_hcp

SECRET_KEY=your_secret_key

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=30

GROQ_API_KEY=your_groq_api_key

GROQ_MODEL=llama-3.3-70b-versatile
```

---

# 📸 Screenshots

## Dashboard

_Add screenshot here_

---

## AI Assistant

_Add screenshot here_

---

## Interaction Form

_Add screenshot here_

---

## HCP Management

_Add screenshot here_

---

# 🎯 Future Enhancements

- Voice-to-text interaction logging
- OCR for visiting cards
- Calendar integration
- AI-generated follow-up recommendations
- Email integration
- Analytics dashboard
- Offline support
- Multi-language support
- Role-based permissions
- Docker deployment
- CI/CD pipeline

---

# 📚 Learning Highlights

This project demonstrates practical experience with:

- Full-Stack Development
- FastAPI REST APIs
- React + TypeScript
- SQLAlchemy ORM
- MySQL Database Design
- Repository-Service Pattern
- JWT Authentication
- LangChain Tool Calling
- LangGraph Agent Workflow
- Prompt Engineering
- AI-assisted Form Automation

---

# 👨‍💻 Author

**Ajay**

- GitHub: https://github.com/ajay398
- LinkedIn: https://www.linkedin.com/in/ajay-kumar-831a38162/

---

# ⭐ If you found this project helpful

Please consider giving this repository a ⭐ on GitHub.

---

## 📄 License

This project is licensed under the MIT License.