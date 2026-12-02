import csv
import json
import os

import requests
from dotenv import load_dotenv

#read csv
with open("employees.csv",newline="") as f:
    rows = list(csv.DictReader(f))

for r in rows:
    r["salary"]= int(r["salary"])
high_earners = [r for r in rows if r["salary"] >50000]
with open("employees.json","w")as f:
    json.dump(rows, f, indent=4)

with open("high_earners.csv","w",newline="") as f:
    writer = csv.DictWriter(f,fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(high_earners)
print(f"Rows read:{len(rows)} | high_earners:{len(high_earners)}")        

# API

load_dotenv()
api_key = os.getenv("API_KEY")

BASE_URL ="https://jsonplaceholder.typicode.com"

try:
    response = requests.get(f"{BASE_URL}/users", timeout=5)
    response.raise_for_status()
    user = response.json()

    u= user[0]
    print(f"{u['id']} - {u['name']} - {u['email']} ")
    
    result = []
    for u in user:
        result.append({
            "id":u.get("id"),
            "name":u.get("name"),
            "email":u.get("email"),
            "city":u.get("address",{}).get("city"),
            "lat":u.get("address",{}).get("geo",{}).get("last"),
            "company": u.get("company",{}).get("name"),
                               
        })
    with open("users.json","w")as f:
        json.dump(result,f,indent=4)
    bad = requests.get(f"{BASE_URL}/user/9999", timeout=5)
    if bad.status_code == 404:
        print("/user/9999 -> 404 not found")
    else:
        bad.raise_for_status()
except requests.exceptions.Timeout:
    print("Error: the request timed out")
except requests.exceptions.ConnectionErrorect:
    print("error: could not connect to the server")
except requests.exceptions.HTTPError as e:
    print("HTTP error:",e)