import json
import requests

BASE_API_URL = "https://api.thingspeak.com"
API_KEY = "T7H40F0X82VGW7L5"

def post_update(field1: int = 20, field2: int = 33):
    url = f"{BASE_API_URL}/update" + "?api_key=" + API_KEY
    payload = {
        "field1": field1,
        "field2": field2
    }
    response = requests.post(url, data=json.dumps(payload), headers={"Content-Type": "application/json"})
    return response.json()

def get_update(field1: int = 20, field2: int = 33):
    url = f"{BASE_API_URL}/update?api_key={API_KEY}&field1={field1}&field2={field2}"
    response = requests.get(url)
    return response.json()

def get_data(channel_id: int = 1529099, results: int = 2) -> list[dict]:
    url = f"{BASE_API_URL}/channels/{channel_id}/feeds.json?results={results}"
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()
    return {data["channel"].get("field1"): data["feeds"][0].get("field1"), data["channel"].get("field2"): data["feeds"][1].get("field2")}

if __name__ == "__main__":
    print(post_update(20, 33))
    print(get_update(20, 33))
    print(get_data(1529099, 2))
