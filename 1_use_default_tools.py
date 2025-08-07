#check the tools available in https://docs.agno.com/tools/toolkits/toolkits

from agno.agent import Agent
#search in web tool tavily.com
from agno.tools.tavily import TavilyTools
from agno.models.groq import Groq

from dotenv import load_dotenv
load_dotenv()

#para ver os modelos disponiveis no Groq https://console.groq.com/docs/models
agent = Agent(
    model=Groq(id="llama-3.3-70b-versatile"),
    tools=[TavilyTools()],
    #debug_mode=True
)

agent.print_response("Use suas ferramentas para ver a temperatura atual de São Paulo")