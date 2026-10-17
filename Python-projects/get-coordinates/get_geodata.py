
import requests

def get_geodata(city):
    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        print("Results:", data.get("results"))
        
        if data.get("results"):
            return {
                "latitude": data["results"][0]["latitude"],
                "longitude": data["results"][0]["longitude"]
            }
        else:
            return None

print(get_geodata("NEW DELHI"))
