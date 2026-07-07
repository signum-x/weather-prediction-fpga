import requests
import json

url = "http://192.168.76.80:8080/get?pressure"

response = requests.get(url)

print(response.text)