import requests

def fetch_github_status():
    r = requests.get("https://github.com")
    return r.status_code
