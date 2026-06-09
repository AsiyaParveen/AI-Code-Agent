import os
import json
import re

CHAT_FOLDER = "chats"
os.makedirs(CHAT_FOLDER, exist_ok=True)

def clean_title(title):
    title = title.lower()
    title = re.sub(r'[^a-z0-9 ]', '', title)
    title = title.strip().replace(" ", "_")
    return title[:40] if title else "chat"

def save_chat(title, data):
    filename = clean_title(title)
    with open(f"{CHAT_FOLDER}/{filename}.json", "w") as f:
        json.dump({"title": title, "messages": data}, f)

def load_chat(title):
    try:
        filename = clean_title(title)
        with open(f"{CHAT_FOLDER}/{filename}.json", "r") as f:
            return json.load(f)["messages"]
    except:
        return []

def list_chats():
    files = os.listdir(CHAT_FOLDER)
    chats = []
    for f in files:
        with open(f"{CHAT_FOLDER}/{f}", "r") as file:
            data = json.load(file)
            chats.append(data["title"])
    return chats

# -------------------------
# 🗑 DELETE SINGLE CHAT
# -------------------------
def delete_chat(title):
    filename = clean_title(title)
    path = f"{CHAT_FOLDER}/{filename}.json"
    if os.path.exists(path):
        os.remove(path)

# -------------------------
# 🧹 DELETE ALL CHATS
# -------------------------
def delete_all_chats():
    files = os.listdir(CHAT_FOLDER)
    for f in files:
        os.remove(f"{CHAT_FOLDER}/{f}")