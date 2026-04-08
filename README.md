<<<<<<< HEAD
# NL2SQL Chatbot with Vanna AI 2.0

This project implements a Natural Language to SQL (NL2SQL) chatbot using Vanna AI 2.0, FastAPI, and SQLite. Users can ask questions in plain English and receive SQL query results, summaries, and visualizations from a clinic management database.

## Features

- **NL2SQL Conversion**: Converts natural language questions to SQL queries using AI
- **SQL Validation**: Ensures only safe SELECT queries are executed
- **Data Visualization**: Generates charts using Plotly
- **Agent Memory**: Learns from interactions to improve future responses
- **REST API**: FastAPI-based endpoints for chat and health checks

## Tech Stack

- **Python 3.10+**
- **Vanna 2.0** (with Gemini LLM and SQLite integration)
- **FastAPI** for the REST API
- **SQLite** as the database
- **Plotly** for chart generation
- **Google Gemini 2.5 Flash** as the LLM provider

## Setup Instructions

### 1. Prerequisites

- Python 3.10 or higher
- A Google Gemini API key (free from [Google AI Studio](https://aistudio.google.com/apikey))

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up API Key

Edit the `.env` file and replace `your-google-gemini-api-key-here` with your actual Google Gemini API key:

```
GOOGLE_API_KEY=your-actual-api-key-here
```

### 4. Create the Database

Run the database setup script to create the SQLite database with dummy data:

```bash
python setup_database.py
```

This will generate `clinic.db` with 200 patients, 15 doctors, 500 appointments, 350 treatments, and 300 invoices.

### 5. Seed Agent Memory

Pre-seed the agent's memory with example question-SQL pairs:

```bash
python seed_memory.py
```

### 6. Run the Application

Start the FastAPI server:

```bash
uvicorn main:app --port 8000
```

The API will be available at `http://localhost:8000`.

## API Documentation

### Endpoints

#### POST /chat

Send a natural language question to get SQL results.

**Request Body:**
```json
{
  "question": "How many patients do we have?"
}
```

**Response:**
```json
{
  "message": "Here are the results for your query...",
  "sql_query": "SELECT COUNT(*) AS total_patients FROM patients",
  "columns": ["total_patients"],
  "rows": [[200]],
  "row_count": 1,
  "chart": {},
  "chart_type": ""
}
```

#### GET /health

Check the health of the system.

**Response:**
```json
{
  "status": "ok",
  "database": "connected",
  "agent_memory_items": 15
}
```

### Interactive API Docs

Visit `http://localhost:8000/docs` for the Swagger UI to test the endpoints interactively.

## Architecture Overview

1. **User Question** → FastAPI endpoint receives the request
2. **Vanna Agent** → Processes the question using Gemini LLM
3. **SQL Generation** → Agent generates appropriate SQL query
4. **Validation** → SQL is validated for safety (SELECT only, no dangerous keywords)
5. **Execution** → Query executed against SQLite database
6. **Results** → Data returned with optional visualization
7. **Learning** → Agent memory updated for future improvements

## Testing

The system has been tested with 20 sample questions covering various query types. See `RESULTS.md` for detailed test results.

## Project Structure

```
project/
├── setup_database.py    # Database creation and dummy data insertion
├── vanna_setup.py       # Vanna 2.0 agent configuration
├── seed_memory.py       # Pre-seeding agent memory with examples
├── main.py              # FastAPI application
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (API keys)
├── README.md            # This file
├── RESULTS.md           # Test results
└── clinic.db            # Generated SQLite database
```

## Notes

- The system uses Google Gemini as the LLM provider for its balance of performance and cost-effectiveness.
- SQL queries are validated to ensure only safe SELECT statements are executed.
- The agent learns from successful interactions to improve future query generation.
- All data is stored locally in SQLite; no external databases required.
=======
# -CogninestAI_Assignment
>>>>>>> 8afd2cf78b8bbdc1f24e5e2743e37c4399e5a199
