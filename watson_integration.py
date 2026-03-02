import os
from dotenv import load_dotenv
from ibm_watsonx_ai.foundation_models import Model

load_dotenv()

class WatsonAI:
    def __init__(self):
        self.api_key = os.getenv("WATSONX_API_KEY")
        self.project_id = os.getenv("WATSONX_PROJECT_ID")
        self.url = os.getenv("WATSONX_URL", "https://au-syd.ml.cloud.ibm.com")
        
        # Using Granite-13b-instruct-v2 as a default food-friendly model
        self.model_id = "ibm/granite-13b-instruct-v2"
        
        self.credentials = {
            "url": self.url,
            "apikey": self.api_key
        }
        
        self.parameters = {
            "decoding_method": "greedy",
            "max_new_tokens": 200,
            "min_new_tokens": 1,
            "repetition_penalty": 1.1
        }
        
        self.model = Model(
            model_id=self.model_id,
            params=self.parameters,
            credentials=self.credentials,
            project_id=self.project_id
        )

    def generate_response(self, prompt):
        if not self.api_key or not self.project_id:
            return "Developer Note: Watsonx API Key or Project ID is missing. Please check your .env file."
            
        try:
            results = self.model.generate_text(prompt=prompt)
            return results
        except Exception as e:
            print(f"Error generating response: {e}")
            return "Sorry, I'm having a bit of trouble thinking right now. Please try again in a moment!"

watson_client = WatsonAI()
