from enum import Enum
from fastapi import FastAPI
from helper import match_to_one
from pydantic import BaseModel

app = FastAPI()

class Role(str, Enum):
    LEADER = "Leader"
    FOLLOWER = "Follower"
    SWITCH = "Switch"

class Style(str, Enum):
    SMOOTH = "Smooth"
    STANDARD = "Standard"
    RHYTHM = "Rhythm"
    LATIN = "Latin"

class StyleProfile(BaseModel):
    role: Role         # only LEADER or FOLLOWER here, never SWITCH
    level: str

class Dancer(BaseModel):
    id: int
    name: str
    styles: dict[Style, StyleProfile]
    height_in: float
    # team: str | None = None
    wants: set[int] = set() #TODO: remove
    excludes: set[int] = set()

class MatchToOneRequest(BaseModel):
    target: Dancer
    dancers: list[Dancer]

class Matchings(BaseModel):
    rankings: list[Dancer]

@app.post("/matchings", response_model=Matchings)
def create_matchings(req: MatchToOneRequest):
    return match_to_one(req.target, req.dancers)