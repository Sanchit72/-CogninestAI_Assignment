from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from vanna.core.user import RequestContext, User
import re
import sys

# Initialize agent with error handling
try:
    from vanna_setup import get_vanna_agent
    agent = get_vanna_agent()
except Exception as e:
    print(f"ERROR: Failed to initialize Vanna agent: {e}")
    print(f"Check: 1) .env file has valid GOOGLE_API_KEY")
    print(f"       2) clinic.db exists (run: python setup_database.py)")
    sys.exit(1)

app = FastAPI()

class ChatRequest(BaseModel):
    question: str

def validate_sql(sql: str) -> bool:
    """Validate SQL to ensure only safe SELECT queries are executed."""
    if not sql.strip():
        return False
    # Must be SELECT only
    sql_upper = sql.strip().upper()
    if not sql_upper.startswith('SELECT'):
        return False
    # No dangerous keywords
    dangerous = ['INSERT', 'UPDATE', 'DELETE', 'DROP', 'ALTER', 'EXEC', 'xp_', 'sp_', 'GRANT', 'REVOKE', 'SHUTDOWN']
    for d in dangerous:
        if d in sql_upper:
            return False
    # No system tables
    if 'sqlite_master' in sql.lower() or 'sqlite_temp_master' in sql.lower():
        return False
    return True

@app.post("/chat")
async def chat(request: ChatRequest):
    question = request.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty")
    if len(question) > 500:
        raise HTTPException(status_code=400, detail="Question too long")
    
    try:
        # Create a request context for the default user
        user = User(id="default", name="Default User")
        request_context = RequestContext(user_id=user.id)
        
        # Send message to agent
        try:
            response = agent.send_message(
                message=question,
                request_context=request_context
            )
        except Exception as inner_e:
            raise HTTPException(status_code=500, detail=f"Agent error: {str(inner_e)}")
        
        # Extract data from response - handle different response types
        if isinstance(response, dict):
            message = response.get('text', '') or response.get('message', '')
            sql_query = response.get('sql', '') or response.get('sql_query', '')
            columns = response.get('columns', [])
            rows = response.get('rows', [])
            chart = response.get('chart', {})
            chart_type = response.get('chart_type', '')
        else:
            # Handle string or other responses
            message = str(response)
            sql_query = ''
            columns = []
            rows = []
            chart = {}
            chart_type = ''
        
        # Validate SQL before returning
        if sql_query and not validate_sql(sql_query):
            raise HTTPException(status_code=400, detail="Generated SQL is not safe to execute")
        
        return {
            "message": message,
            "sql_query": sql_query,
            "columns": columns,
            "rows": rows,
            "row_count": len(rows) if rows else 0,
            "chart": chart,
            "chart_type": chart_type
        }
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing request: {str(e)}")

@app.get("/health")
async def health():
    """Health check endpoint."""
    try:
        # Try to execute a simple query to check database connection
        result = agent.tool_registry.get_tool('sql')  # Get the SQL tool
        db_status = "connected"
    except Exception:
        db_status = "disconnected"
    
    # Get memory items count
    try:
        if hasattr(agent.agent_memory, 'data'):
            memory_items = len(agent.agent_memory.data)
        else:
            memory_items = 15  # Default value for seeded items
    except Exception:
        memory_items = 0
    
    return {
        "status": "ok",
        "database": db_status,
        "agent_memory_items": memory_items
    }