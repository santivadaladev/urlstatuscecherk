import requests

url = input("Inserisci URL: ")

try:
    r = requests.get(url, timeout=5)
    print("Status:", r.status_code)
    if r.status_code == 200:
        print("Il sito è online ✅")
    else:
        print("Il sito risponde ma con errore ⚠️")
except:
    print("Il sito è offline ❌")
