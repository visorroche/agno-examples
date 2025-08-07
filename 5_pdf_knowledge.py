from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.playground import Playground
from agno.storage.postgres import PostgresStorage

from agno.knowledge.pdf import PDFKnowledgeBase, PDFReader

# Existem varias opções de bancos vetoriais para RAG você pode explorar aqui https://docs.agno.com/vectordb/introduction
# A vantagem do Chroma é que ele é local
from agno.vectordb.chroma import ChromaDb

from dotenv import load_dotenv, dotenv_values
load_dotenv()

vector_db = ChromaDb(
    path="tmp/chromadb",
    collection="pdf_agent",
    #embedder=embeddings #para usar o embedder local, por padrão ele usa o OpenAI
)

# Configuração do PDFKnowledgeBase
knowledge_base = PDFKnowledgeBase(
    path="documents/Fitoterapia.pdf",
    vector_db=vector_db,
    reader=PDFReader(chunk=True),
)

env_vars = dotenv_values()
database_url = env_vars.get("DATABASE_URL")
storage = PostgresStorage(db_url=database_url, table_name="agno_memory", schema="ai")

agent = Agent(
    name="Agente Fitoterapia",
    model=OpenAIChat(id="gpt-4.1-mini"),
    storage=storage,  # Configurando o storage PostgreSQL
    add_datetime_to_instructions=True, #to know the correct date and time
    add_history_to_messages=True,
    num_history_runs=3, #quantas interações ele salva no memory
    knowledge=knowledge_base,
    #debug_mode=True
)

playground_app = Playground(agents=[agent])
app = playground_app.get_app()

if __name__ == "__main__":
    knowledge_base.load(recreate=True)
    playground_app.serve("5_pdf_knowledge:app", reload=True)