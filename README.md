# Aanchal Boutique Support

A customer support ticket management dashboard built with **React, FastAPI, SQLite, semantic search, and AI-powered reply generation**.

The application allows users to manage customer support tickets, search for similar tickets using natural language, and generate professional customer-support reply drafts using a locally running open-source language model.

## Features

* **Support Ticket Dashboard:** Displays customer support tickets, including customer name, subject, message, and date.
* **Sample Ticket Data:** Generates 50 realistic sample tickets using Faker.
* **Pagination:** Displays tickets in pages for easier navigation.
* **AI-Powered Semantic Search:** Finds up to three tickets with content similar to a user's search.
* **AI Reply Generation:** Generates customer-support reply drafts based on customer messages.
* **Brand-Tone Prompting:** Guides AI-generated replies to maintain Aanchal Boutique's friendly and professional communication style.
* **Reply Validation:** Checks generated replies for minimum length, placeholders, and certain unsupported commitments.
* **FastAPI Backend:** Provides REST API endpoints for retrieving, searching, and generating ticket replies.
* **React Frontend:** Provides an interactive dashboard for ticket management and AI reply generation.
* **SQLite Database:** Stores ticket information locally.
* **FAISS Search Index:** Enables efficient similarity searches over ticket embeddings.
* **Local LLM Integration:** Uses Ollama with Qwen2.5 1.5B to generate reply drafts locally.

## Technologies Used

| Technology | Purpose |
|---|---|
| React | Frontend user interface |
| JavaScript | Frontend logic and API requests |
| Python | Backend and AI implementation |
| FastAPI | REST API framework |
| SQLite | Ticket database |
| Faker | Sample ticket generation |
| Sentence Transformers | Text embeddings |
| all-MiniLM-L6-v2 | Semantic search embedding model |
| FAISS | Similarity search |
| NumPy | Numerical data management |
| Ollama | Local language model runtime |
| Qwen2.5 1.5B | AI-generated customer-support replies |
| Requests | Communication with the Ollama API |

## Project Structure

```text
aanchal-boutique-support/
│
├── backend/
│   ├── main.py
│   ├── ai_service.py
│   ├── generate_tickets.py
│   ├── build_index.py
│   ├── test_ai_service.py
│   └── requirements.txt
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── .gitignore
├── LICENSE
└── README.md
```

**Note:** `tickets.db`, `tickets.index`, and `ticket_ids.npy` are generated files. They are excluded from Git and can be recreated using the backend scripts.

The Ollama language model is installed separately and is not included in the Git repository.

## How It Works

### 1. Generating Sample Tickets

The `generate_tickets.py` script creates 50 realistic sample support tickets using Faker and saves them in an SQLite database named `tickets.db`.

Each ticket contains:

* Ticket ID
* Customer name
* Customer email
* Subject
* Message body
* Date

### 2. Building the AI Search Index

The `build_index.py` script prepares ticket data for semantic search.

It performs the following steps:

1. Reads ticket information from SQLite.
2. Loads the `sentence-transformers/all-MiniLM-L6-v2` model.
3. Converts ticket messages into numerical embeddings.
4. Normalizes the embeddings.
5. Creates a FAISS index.
6. Saves the index as `tickets.index`.
7. Saves corresponding ticket IDs in `ticket_ids.npy`.

### 3. Searching for Similar Tickets

When a user enters a search query:

1. React sends the query to FastAPI.
2. The backend converts the query into an embedding.
3. FAISS searches for similar ticket embeddings.
4. Matching ticket information is retrieved from SQLite.
5. The API returns up to three similar tickets with similarity scores.
6. React displays the results.

Similarity scores represent text similarity, not the probability that a ticket is the correct answer.

### 4. AI-Powered Reply Generation

The application integrates a locally running language model through Ollama.

The reply-generation process works as follows:

1. The user selects a support ticket in the React dashboard.
2. React sends its ticket ID to the FastAPI `/draft` endpoint.
3. FastAPI retrieves the selected ticket from SQLite.
4. The ticket's customer message is passed to the AI service.
5. The AI service constructs a prompt containing Aanchal Boutique's communication guidelines and the customer message.
6. Ollama runs the Qwen2.5 1.5B model to generate a reply.
7. The generated response passes through validation checks.
8. FastAPI returns the generated draft to React.
9. React displays the draft in a read-only text area.

The AI prompt encourages replies to be:

* Friendly and professional.
* Polite and empathetic.
* Relevant to the customer's concern.
* Clear and understandable.
* Free from invented customer information and unsupported commitments.

**Important:** Generated replies are drafts, not automatically approved customer communications. A human support representative should review every reply before sending it. Validation checks reduce common errors but cannot guarantee that every generated statement is accurate.

## Requirements

Install the following software:

* Python 3.10 or later.
* Node.js and npm.
* Git.
* Ollama.
* Visual Studio Code or another code editor.

An internet connection is required initially to install dependencies and download the necessary AI models.

After installation and model downloads, the application can run locally.

## Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/areebkhan47/aanchal-boutique-support.git

cd aanchal-boutique-support
```

### Step 2: Set Up the Backend

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install backend dependencies:

```bash
python -m pip install -r requirements.txt
```

### Step 3: Generate the Ticket Database

Run:

```bash
python generate_tickets.py
```

This creates the SQLite database and populates it with sample tickets.

### Step 4: Build the AI Search Index

Run:

```bash
python build_index.py
```

This generates:

* `tickets.index` — FAISS similarity-search index.
* `ticket_ids.npy` — mapping between index positions and ticket IDs.

Rebuild the index whenever the ticket dataset changes.

### Step 5: Install Ollama

Download and install Ollama:

https://ollama.com/download

Ollama runs independently of the FastAPI backend.

### Step 6: Download the Language Model

Open a terminal and run:

```bash
ollama pull qwen2.5:1.5b
```

Verify the model installation:

```bash
ollama list
```

You can also test the model:

```bash
ollama run qwen2.5:1.5b
```

Ollama provides a local API at:

`http://localhost:11434`

Keep the Ollama service running while using AI reply generation.

### Step 7: Start the Backend Server

From the `backend` directory, activate the virtual environment if it is not already active.

Run:

```bash
uvicorn main:app --reload
```

The backend API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### Step 8: Set Up the Frontend

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install frontend dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm start
```

The frontend will normally open at:

`http://localhost:3000`

Keep the backend, frontend, and Ollama service running while using the application.

## API Endpoints

### 1. Home

**Method:** GET

**Endpoint:** `/`

Returns a basic response from the backend.

### 2. Get Paginated Tickets

**Method:** GET

**Endpoint:** `/tickets`

Query parameters:

* `page` — page number, starting from 1.
* `size` — number of tickets per page.

Example:

```text
http://127.0.0.1:8000/tickets?page=1&size=10
```

### 3. Find Similar Tickets

**Method:** GET

**Endpoint:** `/similar`

Query parameter:

* `text` — text used for semantic searching.

Example:

```text
http://127.0.0.1:8000/similar?text=I%20need%20a%20dress%20size%20exchange
```

Returns up to three similar tickets with similarity scores.

### 4. Generate AI Reply Draft

**Method:** POST

**Endpoint:** `/draft`

Accepts a ticket ID and generates an AI-powered customer-support reply.

Example request:

```json
{
  "ticket_id": 1
}
```

Example response:

```json
{
  "ticket_id": 1,
  "subject": "Return request",
  "draft": "Hello! Thank you for contacting us. We apologize for any inconvenience. Please share the relevant details so our team can review your request and provide further assistance."
}
```

The actual generated response depends on the selected ticket and model output.

### 5. Legacy Ticket Endpoint

**Method:** GET

**Endpoint:** `/api/tickets`

The original ticket API endpoint is retained for compatibility with the initial version.

## Testing AI Reply Generation

A basic AI service test script is provided:

```bash
python test_ai_service.py
```

This tests reply generation against different customer-support scenarios, including:

* Dress size exchange requests.
* Damaged product complaints.
* Delayed order inquiries.

The generated replies are checked using the configured validation rules.

## Troubleshooting

### Backend is not starting

Check that the virtual environment is activated and backend dependencies are installed.

### Frontend cannot load tickets

Make sure FastAPI is running at:

`http://127.0.0.1:8000`

### Similarity search is unavailable

Make sure the database and FAISS index have been generated.

Run:

```bash
python generate_tickets.py
python build_index.py
```

### AI reply generation is unavailable

Check that:

1. Ollama is installed.
2. The Qwen2.5 1.5B model is downloaded.
3. Ollama is running.
4. The model is available through:

```bash
ollama list
```

5. The backend dependencies are installed.

### Frontend dependencies are missing

Run:

```bash
npm install
```

from the frontend directory.

## License

This project is distributed under the license included in the repository. See the `LICENSE` file for details.


 ## Safety, Automated Testing and Performance

1. Safety Filter

Implemented a keyword-based safety filter in backend/safety.py.

Blocks inappropriate language and possible personal information, including email addresses and phone numbers.

Integrated the safety filter into the /draft API.

Unsafe generated replies are replaced with a safe fallback message.

2. Automated Testing

Automated tests were implemented using pytest.

Test coverage includes:

Safety filter validation.

Similarity search functionality.

AI-generated draft functionality.

Test Results:

Total tests: 17

Passed: 17

Failed: 0

Run tests using:

python -m pytest -v

3. Performance Testing

A load-testing script was implemented in backend/load_test.py to send 10 consecutive requests to the /draft API and measure response times.

Latest recorded benchmark (80-token configuration):

Total requests: 10

Successful requests: 10

Failed requests: 0

Average response time: 6.06 seconds

Minimum response time: 5.40 seconds

Maximum response time: 6.70 seconds

Run the performance test using:

python load_test.py

4. Performance Limitation

The target response time was 2 seconds or less. However, the target was not achieved because local Qwen2.5 1.5B inference is running on the CPU.

Hardware investigation using ollama ps showed 100% CPU usage. The available graphics hardware was Intel UHD Graphics 620, with no NVIDIA GPU detected.

Therefore, response generation is limited by the available hardware and local inference speed.

The token limit was subsequently changed from 80 to 100 for further quality testing. This configuration has not yet been benchmarked, so the performance figures above represent the earlier 80-token configuration.

Conclusion: Safety filtering, automated testing and performance measurement have been implemented successfully. All 17 automated tests passed, and all 10 requests in the recorded benchmark succeeded. The 2-second performance target remains unmet due to hardware limitations.