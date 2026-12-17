import os
from deepagents import create_deep_agent
from langchain.chat_models import init_chat_model
from prompts import RAG_WORKFLOW_INSTRUCTIONS, SUBAGENT_DELEGATION_INSTRUCTIONS, CHUNK_ANALYST_INSTRUCTIONS
from tools import search_documentation, backend
from langchain.messages import HumanMessage


max_concurrent_analysts = 1
INSTRUCTIONS = (
    RAG_WORKFLOW_INSTRUCTIONS + "\n\n"+ "="*80
    + "\n\n" + SUBAGENT_DELEGATION_INSTRUCTIONS.format(
        max_concurrent_analysts = max_concurrent_analysts
    )
)

chunk_analyst_subagent = {
    "name" : "chunk-analyst",
    "description" : (
        "analyse one retrieved documentation chunk file"
        "Pass the use question and a single file path under /retrieved"        
    ),
    "system_prompt" : CHUNK_ANALYST_INSTRUCTIONS
}

model = init_chat_model(
    model = "gpt-5.4",
    model_provider="openai",
    base_url ="https://api.aicredits.in/v1",
    api_key=os.getenv("AICREDITS_API_KEY_2"))
agent = create_deep_agent(
    model = model,
    tools = [search_documentation],
    backend = backend,
    system_prompt=INSTRUCTIONS,
    subagents= [chunk_analyst_subagent]
)

example_query = """summarize the full job description into:
1. role title,  
2. responsibilities,  
3. required skills, and  
4. qualifications."""
result = agent.invoke(
    {"messages":[HumanMessage(content=example_query)]}
)
print(result["messages"][-1].content)