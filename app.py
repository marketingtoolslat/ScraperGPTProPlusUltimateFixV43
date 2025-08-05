from fastapi import FastAPI, Form
from fastapi.responses import JSONResponse
import requests
from bs4 import BeautifulSoup

app = FastAPI()

@app.get("/")
def home():
    return {"message": "✅ ScraperGPT está activo y funcionando"}

@app.post("/scrape")
def scrape(url: str = Form(...)):
    try:
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        text_content = soup.get_text(separator=" ", strip=True)
        return {"url": url, "extracted_text": text_content[:1000]}
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
