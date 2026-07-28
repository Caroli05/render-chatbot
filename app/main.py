from fastapi import FastAPI

app = FastAPI(
    title="WhatsApp Chatbot",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "status": "ok",
        "mensaje": "Mi chatbot está funcionando 🚀"
    }