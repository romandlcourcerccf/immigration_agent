from src.graph.workflow import graph

country = "Serbia"

config = {"configurable": {"thread_id": "unique_conversation_123"}}

graph.invoke({"country": country}, config=config)
