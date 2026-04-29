from flask import Flask
import requests

app = Flask(__name__)

NOTION_TOKEN = "ntn_e74219341475JSJs3VASQSsAUP60ewy3Y5QxMbmVyrU9L0"
DATABASE_ID = "3511ba61ba4380859db2dcee1732ffab"

headers = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28"
}

@app.route("/update-sets")
def update_sets():
    url = "https://api.pokemontcg.io/v2/sets"
    sets = requests.get(url).json()["data"]

    for s in sets:
        search = requests.post(
            f"https://api.notion.com/v1/databases/{DATABASE_ID}/query",
            headers=headers,
            json={
                "filter": {
                    "property": "Nom du set",
                    "title": {
                        "equals": s["name"]
                    }
                }
            }
        )

        search_data = search.json()

    if search.json().get("results"):
            print("Déjà existant :", name)
            #continue

    new_set = {
            "parent": {"database_id": DATABASE_ID},
            "properties": {
                "Nom du set": {
                    "title": [{"text": {"content": s["name"]}}]
                },
                "Année": {
                    "number": int(s["releaseDate"][:4])
                },
                "Nombre de cartes total": {
                    "number": s["total"]
                },
                "Série": {
                    "rich_text": [{"text": {"content": s["series"]}}]
                }
            }
        }

    requests.post(
            "https://api.notion.com/v1/pages",
            headers=headers,
            json=new_set
        )

    return "✅ Terminé"

app.run(port=3000)