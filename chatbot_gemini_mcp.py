import google.generativeai as genai
import httpx


GEMINI_API_KEY = "AIzaSyBzI7AMf8x8d-vFkq3vxIQVRXpdmjTuVzU"
MCP_SERVER_URL = "http://127.0.0.1:8000"

genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(model_name="models/gemini-2.5-flash")



def call_mcp_tool(tool_name, input_data):
    payload = {"tool": tool_name, "input": input_data}
    response = httpx.post(f"{MCP_SERVER_URL}/execute", json=payload)
    return response.json()



def chat_with_bot(user_message):
    response = model.generate_content(user_message)
    return response.text


print("\n✅ Gemini 2.5 + MCP Chatbot Running\n")

while True:
    user_input = input("You: ")
    reply = chat_with_bot(user_input)
    print("Bot:", reply, "\n")
