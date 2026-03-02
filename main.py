import json
import os
from fastapi import FastAPI, Form, Request, Response
from watson_integration import watson_client
from whatsapp_integration import whatsapp_client

app = FastAPI()

# Load menu data
with open("menu.json", "r") as f:
    MENU_DATA = json.load(f)

def construct_prompt(user_query):
    menu_str = json.dumps(MENU_DATA["menu"], indent=2)
    prompt = f"""You are a helpful and friendly AI assistant for '{MENU_DATA['restaurant_name']}'. 
Our menu is:
{menu_str}

Our opening hours are: {MENU_DATA['opening_hours']}
Our contact number is: {MENU_DATA['contact']}

Guidelines:
- If a customer asks for the menu, provide a concise summary.
- If they ask for recommendations, suggest items from our menu based on their preferences.
- Be polite and enthusiastic about food!
- Keep responses short and suitable for WhatsApp.

User: {user_query}
Assistant:"""
    return prompt

@app.post("/webhook")
async def webhook(From: str = Form(...), Body: str = Form(...)):
    print(f"Received message from {From}: {Body}")
    
    # Construct the AI prompt
    prompt = construct_prompt(Body)
    
    # Generate response from Watsonx.ai
    ai_response = watson_client.generate_response(prompt)
    
    # Send the response back via WhatsApp
    whatsapp_client.send_message(From, ai_response)
    
    return Response(content="OK", media_type="text/plain")

@app.get("/")
async def root():
    return {"status": "FoodFRENZY Bot is running!", "restaurant": MENU_DATA["restaurant_name"]}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
