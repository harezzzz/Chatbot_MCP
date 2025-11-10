from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/tools")
def get_tools():
    return {
        "tools": [
            {
                "name": "get_weather",
                "description": "Returns fake weather for a given city",
                "input_schema": {"type": "object", "properties": {"city": {"type": "string"}}}
            },
            {
                "name": "search_files",
                "description": "Search a keyword inside text files in ./docs",
                "input_schema": {"type": "object", "properties": {"keyword": {"type": "string"}}}
            }
        ]
    }

@app.post("/execute")
async def execute_tool(payload: dict):
    tool = payload.get("tool")
    data = payload.get("input")

    if tool == "get_weather":
        return {"result": f"Weather in {data['city']} is sunny (mock)"}

    if tool == "search_files":
        result = []
        for file in os.listdir("./docs"):
            if file.endswith(".txt"):
                with open(f"./docs/{file}") as f:
                    contents = f.read()
                    if data["keyword"].lower() in contents.lower():
                        result.append(file)
        return {"result": result}

    return {"error": "Invalid tool"}
