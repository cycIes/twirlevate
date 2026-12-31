from fastapi import FastAPI
from api_matching import match_to_one
from models import Matchings, MatchToOneRequest

app = FastAPI()

@app.post("/matchings", response_model=Matchings)
def create_matchings(req: MatchToOneRequest):
    return match_to_one(req.target, req.dancers)