import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from vanna import Agent, AgentConfig
from vanna.core.registry import ToolRegistry
from vanna.core.user import UserResolver, User, RequestContext
from vanna.tools import RunSqlTool, VisualizeDataTool
from vanna.integrations.sqlite import SqliteRunner
from vanna.integrations.local.agent_memory import DemoAgentMemory
from vanna.integrations.google import GeminiLlmService

load_dotenv()

class SimpleUserResolver(UserResolver):
    def resolve_user(self, request_context: RequestContext) -> User:
        return User(id="default", name="Default User")

def get_vanna_agent():
    # Validate API Key
    api_key = os.getenv('GOOGLE_API_KEY')
    if not api_key or api_key == 'your-google-gemini-api-key-here':
        raise ValueError("GOOGLE_API_KEY not set in .env file. Get one from https://aistudio.google.com/apikey")
    
    # Find database file
    db_path = Path('clinic.db')
    if not db_path.exists():
        # Try looking in current directory
        db_path = Path(__file__).parent / 'clinic.db'
    if not db_path.exists():
        raise FileNotFoundError(f"clinic.db not found. Run: python setup_database.py")
    
    # LLM Service
    llm = GeminiLlmService(api_key=api_key)

    # SQL Runner - use absolute path
    sql_runner = SqliteRunner(database_path=str(db_path.absolute()))

    # Tool Registry
    tool_registry = ToolRegistry()
    tool_registry.register_local_tool(
        RunSqlTool(sql_runner=sql_runner),
        access_groups=['users']
    )
    tool_registry.register_local_tool(
        VisualizeDataTool(),
        access_groups=['users']
    )

    # Memory
    agent_memory = DemoAgentMemory(max_items=1000)

    # User Resolver
    user_resolver = SimpleUserResolver()

    # Config
    config = AgentConfig()

    # Agent
    agent = Agent(
        llm_service=llm,
        tool_registry=tool_registry,
        user_resolver=user_resolver,
        agent_memory=agent_memory,
        config=config
    )
    return agent