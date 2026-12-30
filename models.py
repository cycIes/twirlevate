from enum import Enum
from pydantic import BaseModel

class Role(str, Enum):
    LEADER = "Leader"
    FOLLOWER = "Follower"
    SWITCH = "Switch"

class Style(str, Enum):
    SMOOTH = "Smooth"
    STANDARD = "Standard"
    RHYTHM = "Rhythm"
    LATIN = "Latin"
    
class Level(str, Enum):
    NEWCOMER = "Newcomer"
    BRONZE = "Bronze"
    SILVER = "Silver"
    GOLD = "Gold"
    NOVICE = "Novice"
    PRECHAMP = "Prechamp"
    CHAMP = "Champ"

class StyleProfile(BaseModel):
    role: Role
    level: Level

class Dancer(BaseModel):
    id: int
    name: str
    styles: dict[Style, StyleProfile]
    height_in: float
    wants: set[int] = set()
    excludes: set[int] = set()

class MatchToOneRequest(BaseModel):
    target: Dancer
    dancers: list[Dancer]

class Matchings(BaseModel):
    rankings: list[Dancer]