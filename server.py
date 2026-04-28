from fastapi import FastAPI

app = FastAPI()
# Список для хранения истории (очистится при перезагрузке сервера)
storage = []

@app.get("/")
def home():
    return {"status": "Messenger API is running"}

@app.get("/get_messages")
def get_messages():
    return storage

@app.post("/send")
def send(user: str, text: str):
    message = {"user": user, "text": text}
    storage.append(message)
    return {"status": "ok"}
