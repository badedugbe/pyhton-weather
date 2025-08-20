from dotenv import load_dotenv
import requests
import os
from pprint import pprint

load_dotenv()
def get_weather(city = 'Regensburg'):
    
    request_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv('API_KEY')}&units=metric"

    # print(request_url)
    weaather = requests.get(request_url).json()
    return weaather

if __name__ == "__main__":
    city = input("\nEnter the city name: \n")
    # Check empy input or just spaces
    if not bool(city.strip()):
        city = 'Regensburg'
    weather = get_weather(city)
    pprint(weather)
