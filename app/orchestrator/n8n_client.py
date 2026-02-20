import requests

N8N_URL = "http://n8n:5678"

def health_check():
    r = requests.get(f"{N8N_URL}/healthz")
    return r.status_code == 200

def trigger_webhook(path, payload):
    return requests.post(f"{N8N_URL}/webhook/{path}", json=payload)

def list_workflows():
    return requests.get(f"{N8N_URL}/rest/workflows")
