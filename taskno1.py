import requests

# Enter your GitHub username here
username = "khizar-473"

# GitHub API URL for user repos
url = f"https://api.github.com/users/{username}/repos"

# Send GET request
response = requests.get(url)

if response.status_code == 200:
    repos = response.json()  # convert response to JSON
    print(f"\n--- Public Repositories of {username} ---\n")
    for repo in repos:
        print(f"- {repo['name']}")
else:
    print("Failed to fetch data. Check your username or internet connection.")
