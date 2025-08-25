from modules.osint_apis import numverify_api
from modules.osint_apis import social_media_checker_api

def check_phone(phone_number, country_code, social_api_key):
    print("\n🔍 Checking Phone Number Details...")
    data = numverify_api.validate_phone(phone_number, country_code)
    if data.get("valid"):
        print(f"\n📞 Phone Number Lookup Result:")
        print(f"   📌 Number: {data.get('international_format', phone_number)}")
        print(f"   📌 Carrier: {data.get('carrier', 'Unknown')} - Location: {data.get('location', 'Unknown')}")
        print(f"   📌 Country: {data.get('country_name', 'Unknown')} ({data.get('country_code', 'Unknown')})")
        print(f"   📌 Line Type: {data.get('line_type', 'Unknown')}")

        print("\n🌐 Checking Social Media Profiles...")
        social_media = social_media_checker_api.check_social_media(phone_number, social_api_key)
        if social_media:
            for platform, status in social_media.items():
                print(f"   📌 {platform}: {'Exists' if status else 'Not Found'}")
        else:
            print("   ⚠️ Could not check social media profiles.")
    else:
        print(f"[❌] No information found for {phone_number}")
