import requests
from utils import greet

def main():
    print("Fetching GitHub homepage...")
    r = requests.get("https://github.com")
    print("Status code:", r.status_code)
    greet("Tester")

if __name__ == "__main__":
    main()