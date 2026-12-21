import requests

api_key = input("Paste key: ")

def ask(system):
    r = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers={"Authorization": f"Bearer {api_key}"},
        json={
            "model": "nvidia/nemotron-3.5-lightning:free",
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": "What is a contract?"},
            ],
        },
    )
    print(r.json()["choices"][0]["message"]["content"])

ask("You are a simple teacher.")
ask("You are a formal lawyer.")