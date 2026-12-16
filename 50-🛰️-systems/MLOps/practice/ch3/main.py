from fastapi import FastAPI
import pyjokes

app = FastAPI()

@app.get("/")
async def root(): # define the root endpoint
    random_joke = pyjokes.get_joke("en", "neutral")
    return {"random_joke": random_joke}
