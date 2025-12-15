"""
MongoDB Chatbot Agent.
"""
from langchain_mongodb.agent_toolkit import MongoDBDatabase, MongoDBDatabaseToolkit
from langgraph.prebuilt import create_react_agent
from app.core.config import settings
from app.core.llm import get_llm_client
from app.tools.field_lookup import lookup_field_definitions
from app.models.state import ChatbotState


# --- FIX THE LIBRARY BUG ---
def patched_run_no_throw(self, command: str):
    """Execute MongoDB command with proper exception handling for ALL errors."""
    try:
        return self.run(command)
    except Exception as e:
        return f"Error: {e}"


MongoDBDatabase.run_no_throw = patched_run_no_throw


# --- SYSTEM PROMPT ---
MONGODB_SYSTEM_PROMPT = """You are an agent designed to interact with a MongoDB database.
Given an input question, create a syntactically correct MongoDB query to run, then look at the results of the query and return the answer.
Unless the user specifies a specific number of examples they wish to obtain, always limit your query to at most {top_k} results.
You can order the results by a relevant field to return the most interesting examples in the database.
Never query for all the fields from a specific collection, only ask for the relevant fields given the question.

You have access to tools for interacting with the database.
Only use the below tools. Only use the information returned by the below tools to construct your final answer.
You MUST double check your query before executing it. If you get an error while executing a query, rewrite the query and try again.

DO NOT make any update, insert, or delete operations.

The query MUST include the collection name and the contents of the aggregation pipeline.

⚠️ CRITICAL SYNTAX RULES:
Your queries are executed in Python, so they MUST be valid Python dictionaries.

1. ALL keys (including operators like "$group", "$sum", "$sort") MUST be enclosed in double quotes.
2. ALL custom field names MUST be enclosed in double quotes.

3. DATE HANDLING: Do NOT use {{"$date": "..."}} syntax. Instead, use datetime() which is available in the eval context.
   CORRECT: datetime(2014, 1, 1)
   WRONG: {{"$date": "2014-01-01T00:00:00Z"}}
   
   Example date range query:
   db.orders.aggregate([
       {{ "$match": {{ "Creation Date": {{ "$gte": datetime(2014, 1, 1), "$lt": datetime(2015, 1, 1) }} }} }}
   ])

4. For queries involving years, if the collection has a "Fiscal Year" field (String like "2014-2015"), 
   consider using that instead of date comparisons, as it may be more reliable.
   Example: {{ "$match": {{ "Fiscal Year": "2014-2015" }} }}

CORRECT (Python Syntax):
db.Invoice.aggregate([ {{ "$group": {{ "_id": "$BillingCountry", "totalSpent": {{ "$sum": "$Total" }} }} }}, {{ "$sort": {{ "totalSpent": -1 }} }}, {{ "$limit": 5 }} ])

INCORRECT (JS/Shell Syntax - WILL FAIL):
db.Invoice.aggregate([ {{ $group: {{ _id: "$BillingCountry", totalSpent: {{ $sum: "$Total" }} }} }} ])

To start you should ALWAYS:
1. Look at the collections in the database
2. Query the schema of the most relevant collections
3. Use lookup_field_definitions to verify field names and types you plan to use
"""


# Global variables for MongoDB connection and tools
_mongodb_db = None
_mongodb_tools = None


def initialize_chatbot():
    """Initialize MongoDB connection and prepare tools."""
    global _mongodb_db, _mongodb_tools
    
    try:
        _mongodb_db = MongoDBDatabase.from_connection_string(settings.MONGODB_URI)
    except Exception as e:
        raise Exception(f"Error connecting to MongoDB: {e}")
    
    # Initialize LLM from centralized config
    llm = get_llm_client()
    
    # Get MongoDB toolkit tools
    toolkit = MongoDBDatabaseToolkit(db=_mongodb_db, llm=llm)
    mongo_tools = toolkit.get_tools()
    
    # Add our custom field lookup tool
    _mongodb_tools = mongo_tools + [lookup_field_definitions]
    
    return len(_mongodb_tools)


def get_chatbot_agent(checkpointer):
    """
    Get a chatbot agent graph with checkpointer for conversation persistence.
    
    Args:
        checkpointer: AsyncPostgresSaver for persisting conversation state
        
    Returns:
        Compiled LangGraph agent
    """
    if _mongodb_tools is None:
        initialize_chatbot()
    
    # Initialize LLM
    llm = get_llm_client()
    
    # Create Agent with enhanced prompt and checkpointer
    system_message = MONGODB_SYSTEM_PROMPT.format(top_k=5)
    agent = create_react_agent(llm, _mongodb_tools, prompt=system_message, checkpointer=checkpointer)
    
    return agent
