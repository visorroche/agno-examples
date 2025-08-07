from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.playground import Playground
from agno.storage.postgres import PostgresStorage
from agno.memory.v2.memory import Memory
from agno.memory.v2.db.postgres import PostgresMemoryDb

from dotenv import load_dotenv, dotenv_values
load_dotenv()
env_vars = dotenv_values()
database_url = env_vars.get("DATABASE_URL")

storage = PostgresStorage(db_url=database_url, table_name="agno_history", schema="ai")
memory = PostgresMemoryDb(db_url=database_url, table_name="agno_memory", schema="ai")

memory = Memory(
    model=OpenAIChat(id="gpt-4.1-mini"),
    db=memory,
)

agent = Agent(
    name="Agente Memória",
    model=OpenAIChat(id="gpt-4.1-mini"),
    storage=storage,  # Configurando o storage PostgreSQL
    add_datetime_to_instructions=True, #to know the correct date and time
    add_history_to_messages=True,
    num_history_runs=3, #quantas interações ele salva no memory
    memory=memory,
    enable_agentic_memory=True
    #debug_mode=True
)

playground_app = Playground(agents=[agent])
app = playground_app.get_app()

if __name__ == "__main__":
    playground_app.serve("6_use_memory:app", reload=True)