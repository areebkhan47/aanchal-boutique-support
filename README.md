# Aanchal Boutique Support

An AI-powered customer support dashboard for Aanchal Boutique. The application helps support agents find similar historical tickets, generate professional AI-assisted replies, review and edit responses, and save approved replies.

## Live Demo

- **Frontend:** https://aanchal-boutique-support.vercel.app/
- **Backend API:** https://aanchal-boutique-support-production.up.railway.app/
- **API Documentation:** https://aanchal-boutique-support-production.up.railway.app/docs
- **GitHub Repository:** https://github.com/areebkhan47/aanchal-boutique-support

## Features

### 1. Customer Ticket Management
- Stores 50 sample customer support tickets.
- Displays customer names, subjects, messages, and dates.
- Supports pagination through the FastAPI backend.
- Uses SQLite for persistent storage.

### 2. AI Similar Ticket Search
- Uses Sentence Transformers (`all-MiniLM-L6-v2`) to generate text embeddings.
- Uses FAISS for efficient similarity search.
- Finds the three most similar historical support tickets.
- Displays similarity scores for search results.

### 3. AI Reply Generation
- Generates professional customer support replies using AI.
- Uses Groq API with the `openai/gpt-oss-20b` model in the deployed application.
- Supports local Ollama inference with Qwen2.5 1.5B.
- Uses prompts designed for polite, empathetic, and responsible responses.
- Includes reply validation to reject placeholders and unsupported commitments.

### 4. Safety Checks
- Checks generated replies for inappropriate language.
- Checks for potentially exposed personal information.
- Rejects unsafe content and uses a fallback response when necessary.

### 5. Reply Review and Saving
- Allows agents to edit AI-generated replies.
- Provides a Save function for approved replies.
- Stores approved replies in SQLite.
- Links every saved reply to its original customer ticket.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React |
| Backend | Python, FastAPI |
| Database | SQLite |
| AI Embeddings | Sentence Transformers |
| Similarity Search | FAISS |
| Cloud AI | Groq API |
| Local AI | Ollama, Qwen2.5 1.5B |
| Backend Hosting | Railway |
| Frontend Hosting | Vercel |
| Testing | Pytest |

## Project Structure

```text
aanchal-boutique-support/
│
├── backend/
│   ├── main.py
│   ├── ai_service.py
│   ├── safety.py
│   ├── generate_tickets.py
│   ├── build_index.py
│   ├── requirements.txt
│   └── tests/
│       ├── test_safety.py
│       ├── test_similarity.py
│       ├── test_draft.py
│       └── test_save_reply.py
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   └── package.json
│
├── .gitignore
└── README.md
```

Generated database and FAISS index files are created separately and are not required to be committed to GitHub.

## Local Installation and Setup

### Requirements

- Python 3.10 or later
- Node.js and npm
- Git
- Groq API key for cloud AI, or Ollama for local AI

### 1. Clone the Repository

```bash
git clone https://github.com/areebkhan47/aanchal-boutique-support.git
cd aanchal-boutique-support
```

### 2. Set Up the Backend

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure AI Provider

For Groq, configure the environment variables in PowerShell:

```powershell
$env:AI_PROVIDER = "groq"
$env:GROQ_MODEL = "openai/gpt-oss-20b"
$env:GROQ_API_KEY = "YOUR_GROQ_API_KEY"
```

For local Ollama:

```powershell
ollama pull qwen2.5:1.5b
$env:AI_PROVIDER = "ollama"
```

Keep API keys private. Never commit them to GitHub.

### 4. Start the Backend

From the backend directory:

```bash
uvicorn main:app --reload
```

Backend:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

The application initializes its database and search resources during startup.

### 5. Start the Frontend

Open another terminal:

```powershell
cd frontend
npm install
npm start
```

Frontend:

```text
http://localhost:3000
```

For local backend testing, configure the frontend API base URL in `frontend/src/App.js` to:

```javascript
http://127.0.0.1:8000
```

For the deployed application, use the Railway backend URL.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/tickets` | Retrieve paginated customer tickets |
| GET | `/similar` | Search for similar historical tickets |
| POST | `/draft` | Generate an AI reply for a selected ticket |
| POST | `/save-reply` | Save an edited and approved reply |

### Example: Retrieve Tickets

```text
GET /tickets?page=1&size=10
```

### Example: Search Similar Tickets

```text
GET /similar?text=return request
```

### Example: Generate an AI Reply

```json
POST /draft

{
  "ticket_id": 1
}
```

### Example: Save an Approved Reply

```json
POST /save-reply

{
  "ticket_id": 1,
  "reply_text": "Thank you for contacting Aanchal Boutique. Our team will review your request and guide you through the next steps."
}
```

## Testing

Backend tests were implemented using Pytest.

The project includes tests for:

- Safety validation.
- Similar ticket search.
- AI draft generation.
- Saving approved replies.
- Invalid and missing ticket handling.
- Empty reply validation.

Recorded test results:

| Test Group | Result |
|---|---:|
| Safety, similarity, and draft tests | 17 passed |
| Save-reply tests | 4 passed |
| Total recorded tests | 21 passed |

Run the tests from the backend directory:

```bash
python -m pytest tests/ -v
```

### Performance Testing

A local CPU-based load test was performed using 10 API requests.

With the earlier 80-token Ollama configuration:

- Successful requests: 10/10
- Average response time: approximately 6.06 seconds
- Minimum response time: approximately 5.40 seconds
- Maximum response time: approximately 6.70 seconds

The local CPU-based configuration did not meet the original two-second response target. The deployed application uses Groq for cloud-based AI inference.

## Deployment

### Frontend — Vercel

The React frontend is deployed on Vercel:

https://aanchal-boutique-support.vercel.app/

### Backend — Railway

The FastAPI backend is deployed on Railway:

https://aanchal-boutique-support-production.up.railway.app/

The backend uses a Railway persistent volume mounted at `/data` for application data.

The deployed frontend communicates with the backend through its public Railway URL. CORS is configured to allow the Vercel frontend domain.

Cloud AI credentials are stored as private Railway environment variables.

## Application Workflow

1. The agent opens the customer support dashboard.
2. The application displays customer tickets.
3. The agent searches for similar historical tickets.
4. The agent selects a customer ticket.
5. The AI generates a suggested reply.
6. The agent reviews and edits the generated response.
7. The agent saves the approved reply.
8. The backend stores the reply in SQLite, linked to its ticket.

## Important Note

AI-generated replies are suggestions and should be reviewed by a human support agent before being approved or sent to a customer.

---

**Project:** Aanchal Boutique Support  
**Type:** AI-Powered Customer Support Application  
**Frontend:** React  
**Backend:** FastAPI  
**Database:** SQLite