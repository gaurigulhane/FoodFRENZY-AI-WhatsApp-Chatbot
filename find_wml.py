import os
import requests
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("WATSONX_API_KEY")

def get_token(api_key):
    token_url = "https://iam.cloud.ibm.com/identity/token"
    headers = {"Content-Type": "application/x-www-form-urlencoded"}
    data = f"grant_type=urn:ibm:params:oauth:grant-type:apikey&apikey={api_key}"
    response = requests.post(token_url, headers=headers, data=data)
    if response.status_code == 200:
        return response.json()["access_token"]
    return None

def find_wml(token):
    # WML resource ID is 'pm-20'
    url = "https://resource-controller.cloud.ibm.com/v2/resource_instances?resource_id=pm-20"
    headers = {"Authorization": f"Bearer {token}"}
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
        resources = response.json().get("resources", [])
        if not resources:
            print("No Watson Machine Learning (pm-20) instances found.")
        for r in resources:
            print(f"WML Name: {r.get('name')}")
            print(f"  GUID: {r.get('guid')}")
            print(f"  Region: {r.get('region_id')}")
            print(f"  State: {r.get('state')}")
    else:
        print(f"Error fetching WML: {response.status_code}")

if __name__ == "__main__":
    t = get_token(api_key)
    if t:
        find_wml(t)
