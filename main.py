from fastapi import FastAPI, UploadFile, File, Form
from agent.core import run_simulation

app = FastAPI(title="Ad Simulation API")

@app.get("/")
def home():
    return {"message": "Ad Agent is running in the cloud!"}

@app.post("/simulate")
async def simulate(
    file: UploadFile = File(...),
    num_users: int = Form(20),
    impressions: int = Form(1000)
):
    contents = await file.read()
    results = run_simulation(contents, num_users=num_users, impressions=impressions)
    return results