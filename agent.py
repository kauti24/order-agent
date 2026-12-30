import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from tools.tools import get_order, order_total

load_dotenv()  # reads the .env file
client = OpenAI()  # picks up OPENAI_API_KEY

# The Python functions the agent is allowed to run
available_tools = {"get_order": get_order, "order_total": order_total}

# How we describe those functions to the AI
with open("tools/tools.json") as file:
    tool_descriptions = json.load(file)

messages = [{"role": "user", "content": input("Ask about an order: ")}]

# The agent loop: think, use a tool, look at the result, repeat
for step in range(int(os.environ["MAX_STEPS"])):
    response = client.responses.create(
        model=os.environ["MODEL_NAME"],
        instructions="Answer order questions. Always use the tools for facts and maths.",
        input=messages,
        tools=tool_descriptions,
    )
    messages += response.output
    tool_calls = [item for item in response.output if item.type == "function_call"]

    if not tool_calls:  # no tool needed, so this is the answer
        print("Agent:", response.output_text)
        break

    for call in tool_calls:
        arguments = json.loads(call.arguments)
        print("Using tool:", call.name, arguments)
        result = available_tools[call.name](**arguments)
        messages.append({
            "type": "function_call_output",
            "call_id": call.call_id,
            "output": json.dumps(result),
        })
else:
    print("Agent: stopped, too many steps")