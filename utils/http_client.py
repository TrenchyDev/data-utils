import urllib.request
import json

def get(url, headers=None):
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())

def post(url, data, headers=None):
    h = {"Content-Type": "application/json"}
    h.update(headers or {})
    body = json.dumps(data).encode()
    req = urllib.request.Request(url, data=body, headers=h, method="POST")
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode())

# updated: 409
