from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.playground import Playground
from agno.storage.postgres import PostgresStorage

from dotenv import load_dotenv, dotenv_values
load_dotenv()

env_vars = dotenv_values()
database_url = env_vars.get("DATABASE_URL")
storage = PostgresStorage(db_url=database_url, table_name="agno_history", schema="ai")

agent = Agent(
    name="Agente de vendas",
    model=OpenAIChat(id="gpt-4.1-mini"),
    instructions="Você é um assistente de vendas de uma empresa de software",
    storage=storage,  # Configurando o storage PostgreSQL
    add_datetime_to_instructions=True, #to know the correct date and time
    add_history_to_messages=True,
    num_history_runs=3, #quantas interações ele salva no memory
    #debug_mode=True
)

playground_app = Playground(agents=[agent])
app = playground_app.get_app()

if __name__ == "__main__":
    playground_app.serve("4_use_history:app", reload=True)