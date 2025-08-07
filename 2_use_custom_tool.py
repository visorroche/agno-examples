from agno.agent import Agent
from agno.models.openai import OpenAIChat

from dotenv import load_dotenv
load_dotenv()

def celsius_to_fahrenheit(celsius: float) -> float:
    """
    Convert a temperature from Celsius to Fahrenheit.

    Args:
        celsius (float): The temperature in Celsius.

    Returns:
        float: The temperature in Fahrenheit.
    """
    return (celsius * 9/5) + 32

agent = Agent(
    model=OpenAIChat(id="gpt-4.1-mini"),
    tools=[celsius_to_fahrenheit],
    #debug_mode=True
)

agent.print_response("Quanto é 30 graus Celsius em Fahrenheit?")