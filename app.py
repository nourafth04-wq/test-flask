from flask import Flask
app = Flask(__name__)

@app.get("/")
def home():
    return "<h1>Flask déployé sur Proxmox</h1>"
