import requests
import urllib.parse

# -------------------- Full Name Search --------------------
def check_full_name(full_name):
    print("\n🔍 Searching for Public Records and Social Media Profiles...")

    encoded_name = urllib.parse.quote(full_name)

    search_sites = {
        "PeekYou": f"https://www.peekyou.com/{encoded_name}",
        "WhitePages": f"https://www.whitepages.com/name/{encoded_name}",
        "Spokeo": f"https://www.spokeo.com/{encoded_name}",
        "FastPeopleSearch": f"https://www.fastpeoplesearch.com/name/{encoded_name}",
        "LinkedIn": f"https://www.linkedin.com/search/results/people/?keywords={encoded_name}",
        "Facebook": f"https://www.facebook.com/search/top?q={encoded_name}",
        "Twitter": f"https://twitter.com/search?q={encoded_name}",
        "Google Dork": f"https://www.google.com/search?q=%22{encoded_name}%22+site:linkedin.com",
        "Google PDF Search": f"https://www.google.com/search?q=%22{encoded_name}%22+filetype:pdf",
        "Intelius": f"https://www.intelius.com/search/people?query={encoded_name}",
        "BeenVerified": f"https://www.beenverified.com/app/people-search/{encoded_name}",
        "TruthFinder": f"https://www.truthfinder.com/search/{encoded_name}",
        "Instant Checkmate": f"https://www.instantcheckmate.com/people/{encoded_name}",
        "PeopleFinder": f"https://www.peoplefinder.com/people/{encoded_name}",
        "Radaris": f"https://radaris.com/p/{encoded_name}",
        "ZabaSearch": f"https://www.zabasearch.com/search/?q={encoded_name}",
        "PeopleSmart": f"https://www.peoplesmart.com/people/{encoded_name}",
        "USSearch": f"https://www.ussearch.com/people-search/{encoded_name}",
        "PeopleLooker": f"https://www.peoplelooker.com/people/{encoded_name}",
        "MyLife": f"https://www.mylife.com/{encoded_name}",
        "CheckPeople": f"https://www.checkpeople.com/people-search/{encoded_name}",
        "PublicRecordsNow": f"https://publicrecordsnow.com/people-search/{encoded_name}",
        "CocoFinder": f"https://cocofinder.com/people/{encoded_name}",
        "USA People Search": f"https://www.usapeoplesearch.com/search?name={encoded_name}",
        "LocatePeople": f"https://www.locatepeople.org/people/{encoded_name}",
        "VerifiedPeople Search": f"https://www.verifiedpeoplesearch.com/people-search/{encoded_name}",
        "AnyWho": f"https://www.anywho.com/name/{encoded_name}",
        "Pipl": f"https://pipl.com/search/?q={encoded_name}",
        "Google LinkedIn Profile": f"https://www.google.com/search?q=site:linkedin.com+{encoded_name}",
        "Google Facebook Profile": f"https://www.google.com/search?q=site:facebook.com+{encoded_name}",
        "Google Twitter Profile": f"https://www.google.com/search?q=site:twitter.com+{encoded_name}"
    }

    for site, url in search_sites.items():
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"[✅] {site} Profile Found: {url}")
            else:
                print(f"[❌] {site} Not Found or Inaccessible")
        except requests.exceptions.RequestException:
            print(f"[⚠️] {site} Request Timed Out or Failed")


# -------------------- Social Media Lookup --------------------
def check_social(username):
    social_media_sites = {
        "Twitter": f"https://twitter.com/{username}",
        "Facebook": f"https://www.facebook.com/{username}",
        "Instagram": f"https://www.instagram.com/{username}",
        "LinkedIn": f"https://www.linkedin.com/in/{username}",
        "GitHub": f"https://github.com/{username}",
        "TikTok": f"https://www.tiktok.com/@{username}",
        "Reddit": f"https://www.reddit.com/user/{username}",
        "YouTube": f"https://www.youtube.com/c/{username}",
        "Pinterest": f"https://www.pinterest.com/{username}",
        "Snapchat": f"https://www.snapchat.com/add/{username}",
        "Tumblr": f"https://{username}.tumblr.com",
        "Flickr": f"https://www.flickr.com/photos/{username}",
        "Medium": f"https://medium.com/@{username}"
    }

    print("\n🔍 Checking Social Media Accounts...")
    for platform, url in social_media_sites.items():
        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                print(f"[✅] {platform} Profile Found: {url}")
            else:
                print(f"[❌] {platform} Not Found")
        except requests.exceptions.RequestException:
            print(f"[⚠️] {platform} Request Timed Out or Failed")

# -------------------- Phone Number Lookup --------------------
def check_phone(phone_number, country_code, social_api_key):
    api_key = "7f55b3c3b910f9cf66d9db0ac0da7e66"
    # 7f55b3c3b910f9cf66d9db0ac0da7e66"
    # Note: You overwrite social_api_key here, so remove this line to use passed key
    # social_api_key = "70d3db6507mshfecee9e6256b547p157a9fjsn989db376b553"

    url = f"http://apilayer.net/api/validate?access_key={api_key}&number={phone_number}&country_code={country_code}&format=1"

    print("\n🔍 Checking Phone Number Details...")

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            try:
                data = response.json()
                if data.get("valid"):
                    print(f"\n📞 Phone Number Lookup Result:")
                    print(f"   📌 Number: {data.get('international_format', phone_number)}")
                    print(f"   📌 Carrier: {data.get('carrier', 'Unknown')} - Location: {data.get('location', 'Unknown')}")
                    print(f"   📌 Country: {data.get('country_name', 'Unknown')} ({data.get('country_code', 'Unknown')})")
                    print(f"   📌 Line Type: {data.get('line_type', 'Unknown')}")

                    print("\n🌐 Checking Social Media Profiles...")
                    social_media = check_social_media(phone_number, social_api_key)
                    if social_media:
                        for platform, status in social_media.items():
                            print(f"   📌 {platform}: {'Exists' if status else 'Not Found'}")
                    else:
                        print("   ⚠️ Could not check social media profiles.")
                else:
                    print(f"[❌] No information found for {phone_number}")
            except ValueError:
                print("❌ Error: API returned invalid JSON data")
        else:
            print(f"❌ Error: API request failed with status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: Could not reach the API ({e})")

def check_social_media(phone_number, api_key):
    url = "https://rapidapi.com/alreadycoded/api/website-emails-social-media-pages-link-extractor/playground/apiendpoint_a5ee15fd-1f73-469c-8ecb-9f1d5bac15c4"
    headers = {
        "X-RapidAPI-Key": api_key,
        "X-RapidAPI-Host": "website-emails-social-media-pages-link-extractor.p.rapidapi.com"
    }
    params = {
        "phone": phone_number
    }
    try:
        response = requests.get(url, headers=headers, params=params, timeout=10)
        if response.status_code == 200:
            result = response.json()
            platforms = ["facebook", "instagram", "twitter", "snapchat", "google"]
            return {p.capitalize(): result.get(p, False) for p in platforms}
        else:
            print(f"❌ Social Media API Error: {response.status_code}")
            return None
    except requests.exceptions.RequestException as e:
        print(f"❌ Could not reach Social Media API ({e})")
        return None

# -------------------- GeoIP Lookup --------------------
def check_geoip(ip_address):
    url = f"http://ip-api.com/json/{ip_address}?fields=status,country,regionName,city,lat,lon,isp,query"
    print("\n🌍 🔍 Checking GeoIP Information...")

    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data.get("status") == "success":
                print(f"\n🌎 GeoIP Lookup Result for {data.get('query')}:")
                print(f"   📌 Country: {data.get('country', 'Unknown')} ({data.get('regionName', 'Unknown')})")
                print(f"   📌 City: {data.get('city', 'Unknown')}")
                print(f"   📌 Latitude/Longitude: {data.get('lat', 'Unknown')}, {data.get('lon', 'Unknown')}")
                print(f"   📌 ISP: {data.get('isp', 'Unknown')}")
            else:
                print(f"[❌] No information found for {ip_address}")
        else:
            print(f"❌ Error: API request failed with status {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: Could not reach the API ({e})")

# -------------------- Main OSINT Tool --------------------
def main():
    print("\n🔎 OSINT Finder: People Search, Phone Lookup & GeoIP Tool")
    print("1️⃣  Search by Full Name")
    print("2️⃣  Search Social Media by Username")
    print("3️⃣  Lookup Phone Number Details")
    print("4️⃣  Perform GeoIP Lookup on an IP Address")

    choice = input("\nEnter your choice (1/2/3/4): ").strip()

    if choice == "1":
        full_name = input("\nEnter the Full Name (First Last): ").strip()
        check_full_name(full_name)

    elif choice == "2":
        username = input("\nEnter the Username: ").strip()
        check_social(username)

    elif choice == "3":
        phone_number = input("\nEnter the Phone Number (without country code, e.g., 4168776497): ").strip()
        country_code = input("\nEnter the Country Code (e.g., US, CA, IN, UK): ").strip().upper()
        social_api_key = input("\nEnter your Social Media Checker API Key (RapidAPI): ").strip()
        check_phone(phone_number, country_code, social_api_key)

    elif choice == "4":
        ip_address = input("\nEnter the IP Address: ").strip()
        check_geoip(ip_address)

    else:
        print("\n❌ Invalid choice. Please select 1, 2, 3, or 4.")

if __name__ == "__main__":
    main()
