import requests
response = requests.get('https://www.realformstudio.com')
text= response.text
print(response.status_code)
print(text)
"""# Prints the HTTP status codeprint(response.json())
 # Prints the response in JSON format
 #This script sends a GET request to the GitHub API
 """