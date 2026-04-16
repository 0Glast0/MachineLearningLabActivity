import requests

url = "http://127.0.0.1:8000/predict"

# A sample house in Sao Paulo to test our API
sample_house_data = {
    "city": "Sao Paulo",
    "area": 85.0,
    "rooms": 2.0,
    "bathroom": 1.0,
    "parking_spaces": 1.0,
    "floor": "5",
    "animal": "accept",
    "furniture": "furnished",
    "hoa": 800.0
}

print("System: Sending house details to the FastAPI server...")
response = requests.post(url, json=sample_house_data)

print(f"Server Status Code: {response.status_code}")
if response.status_code == 200:
    print(f"System: The predicted total price is R$ {response.json()['predicted_total_price_BRL']}")
else:
    print("System Error:", response.text)