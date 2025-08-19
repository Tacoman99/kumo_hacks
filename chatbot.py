# chatbot/agent.py
from kumo_predict.main import predict_ba, predict_strikeouts, convert_names_to_ids
from langchain_openai import ChatOpenAI
from langchain.agents import create_openai_functions_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.tools import StructuredTool
from pydantic import BaseModel
from typing import List, Tuple
from config import config


# -------------------------------
# Define input schemas
# -------------------------------
class PredictBAInput(BaseModel):
    player_ids: Tuple[int, ...]
    days: int


class PredictSOInput(BaseModel):
    player_ids: Tuple[int, ...]
    days: int


class ConvertNamesToIdsInput(BaseModel):
    names: List[str]


# -------------------------------
# Register tools
# -------------------------------
tools = [
    StructuredTool.from_function(
        name="Convert_names_to_ids",
        func=convert_names_to_ids,
        description="Convert player names into IDs. Input is a list of player names.",
        args_schema=ConvertNamesToIdsInput,
    ),
    StructuredTool.from_function(
        name="Predict_ba",
        func=predict_ba,
        description="Predict batting average for a player over a given number of games.",
        args_schema=PredictBAInput,
    ),
    StructuredTool.from_function(
        name="Predict_so",
        func=predict_strikeouts,
        description="Predict strikeouts for a player over a given number of games.",
        args_schema=PredictSOInput,
    ),
]

# -------------------------------
# LLM backend
# -------------------------------
llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    api_key=config.openai_api_key
)

# -------------------------------
# Prompt (must include input + agent_scratchpad)
# -------------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful baseball assistant. Always call the right tool."),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
])

# -------------------------------
# Build agent
# -------------------------------
agent = create_openai_functions_agent(llm=llm, tools=tools, prompt=prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

# -------------------------------
# Run query
# -------------------------------
def run_query(query: str) -> str:
    """Run a query through the agent (may call a tool) and explain the results to the non-technical user."""
    result = agent_executor.invoke({"input": query})
    return result["output"]
