import os
import ollama

from personal_agent.tools.filesystem import create_directory


tools = [
    {
        "type": "function",
        "function": {
            "name": "create_directory",
            "description": "Cria um diretório dentro do workspace.",
            "parameters": {
                "type": "object",
                "properties": {
                    "name": {
                        "type": "string",
                        "description": "Nome do diretório."
                    }
                },
                "required": ["name"]
            }
        }
    }
]

available_functions = {
    "create_directory": create_directory
}

class Agent:

    def __init__(self):
        self.client = ollama.Client(
            host=os.getenv(
                "OLLAMA_HOST",
                "http://localhost:11434"
            )
        )

        self.model = "qwen2.5:7b-instruct"

        self.messages = [
            {
                "role": "system",
                "content": (
                    "You are a personal assistant. "
                    "Use the available tools whenever the user "
                    "requests an operation they can perform."
                )
            }
        ]

        # Registry of available functions
        self.tools = tools

        self.available_functions = {
            "create_directory": create_directory
        }

    def handle(self, user_input: str) -> str:

        self.messages.append({
            "role": "user",
            "content": user_input
        })

        # Allow multiple tool calls, with a safety limit
        for _ in range(5):

            response = self.client.chat(
                model=self.model,
                messages=self.messages,
                tools=self.tools
            )

            self.messages.append(response.message)

            tool_calls = response.message.tool_calls

            # No more tools requested: return the model response
            if not tool_calls:
                return response.message.content

            # Execute requested functions
            for tool_call in tool_calls:

                function_name = tool_call.function.name
                arguments = tool_call.function.arguments

                function = self.available_functions.get(
                    function_name
                )

                if function is None:
                    result = "Unknown function."
                else:
                    result = function(**arguments)

                # Send the function result back to ollama
                self.messages.append({
                    "role": "tool",
                    "tool_name": function_name,
                    "content": str(result)
                })

        return "Maximum tool execution limit reached."
