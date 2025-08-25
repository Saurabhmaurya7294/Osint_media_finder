import os
import requests

API_KEY = os.getenv("90b99073774b28163d92b492c80b680a")

def validate_phone(phone_number, country_code):
    url = (
        f"http://apilayer.net/api/validate"
        f"?access_key={API_KEY}&number={phone_number}&country_code={country_code}&format=1"
    )
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        return {"error": str(e)}
