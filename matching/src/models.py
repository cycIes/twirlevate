from enum import Enum
from pydantic import BaseModel, Field, field_validator, model_validator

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
    height_in: float = Field(gt=0, lt=100)
    wants: set[int] = set()
    excludes: set[int] = set()

class MatchToOneRequest(BaseModel):
    target: Dancer
    dancers: list[Dancer]

    @field_validator("dancers")
    @classmethod
    def ids_are_unique(cls, dancers):
        """Reject requests where two dancers share an id."""
        ids = [dancer.id for dancer in dancers]
        if len(ids) != len(set(ids)):
            raise ValueError("dancer ids must be unique")
        return dancers

    @model_validator(mode="after")
    def target_not_in_dancers(self):
        """Reject requests where the target is also in the dancers list."""
        if any(dancer.id == self.target.id for dancer in self.dancers):
            raise ValueError("target must not be in dancers")
        return self

class Matchings(BaseModel):
    rankings: list[Dancer]