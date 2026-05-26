import csv
import requests
from fake_useragent import UserAgent
from http import HTTPStatus


def get_websites(csv_path: str) -> list[str]:
    websites: list[str] = []
    try:
        with open(csv_path, 'r') as file:
            reader = csv.reader(file)
            for row in reader:
                #Defensive check to avoid IndexError on empty lines
                if len(row) < 2:
                    continue

                site_url = row[1].strip()
                if "https://" not in site_url:
                    websites.append(f"https://{site_url}")
                else:
                    websites.append(site_url)
    except FileNotFoundError:
        print(f"Error: The file {csv_path} was not found.")

    return websites


def get_user_agent() -> str:
    ua = UserAgent()
    return ua.firefox


def get_status_description(status_code: int) -> str:
    try:
        status = HTTPStatus(status_code)
        return f"{status.value} ({status.name}) - {status.description}"
    except ValueError:
        return f"{status_code} - Unknown Status Code"


def check_website(website: str, user_agent: str):
    try:
        # Perform a quick request using the spoofed browser user-agent header
        response = requests.get(website, headers={"User-Agent": user_agent}, timeout=10)
        print(f"{website} -> {get_status_description(response.status_code)}")
    except requests.exceptions.RequestException:
        print(f"⚠️ Could not reach or connect to {website}")


def main():
    sites: list[str] = get_websites("websites.csv")
    if not sites:
        print("No websites found to analyze.")
        return

    user_agent: str = get_user_agent()
    print(f"Starting analysis using agent: {user_agent}\n")

    for site in sites:
        check_website(site, user_agent)

if __name__ == '__main__':
    main()