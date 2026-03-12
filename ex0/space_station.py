from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=0, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime
    is_operational: bool = True
    notes: Optional[str] = Field(max_length=200)



def space_station():
    data = {
        'station_id': 'ss001',
        'name': 'my_station',
        'crew_size': 15,
        'power_level': 97.5,
        'oxygen_level': 93.56,
        'last_maintenance': '2032-04-23T10:20:30.400+02:30',
        'is_operational': True,
        'notes': 'test 1 2 3'
    }
    station = (SpaceStation(**data))

if __name__ == "__main__":
    space_station()
