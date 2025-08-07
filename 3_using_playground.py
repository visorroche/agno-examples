from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.playground import Playground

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
    name="Conversor de temperatura",
    model=OpenAIChat(id="gpt-4.1-mini"),
    tools=[celsius_to_fahrenheit],
    #debug_mode=True
)

playground_app = Playground(agents=[agent])
app = playground_app.get_app()

if __name__ == "__main__":
    playground_app.serve("3_using_playground:app", reload=True)