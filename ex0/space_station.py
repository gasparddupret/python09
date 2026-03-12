from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(gt=0, le=20)
    power_level: float = Field(ge=0, le=100)
    oxygen_level: float = Field(ge=0, le=100)
    last_maintenance: datetime = Field(
        ...,
        gt=datetime(2030, 1, 1),
        lt=datetime(2100, 1, 1),
        )
    is_operational: bool = True
    notes: Optional[str] = Field(max_length=200)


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


data_2 = {
    'station_id': 'ss001',
    'name': 'my_station',
    'crew_size': 50,
    'power_level': 97.5,
    'oxygen_level': 93.56,
    'last_maintenance': '2032-04-23T10:20:30.400+02:30',
    'is_operational': True,
    'notes': 'test 1 2 3'
}


def space_station() -> None:
    station = (SpaceStation(**data))
    print("Valid stations created:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational is True:
        status = 'Operational'
    else:
        status = 'Not operational'
    print(f"Status: {status}")
    if station.notes:
        print(f"Notes: {station.notes}")


def bad_station() -> None:
    station = (SpaceStation(**data_2))
    print("Expected validation error:")
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    if station.is_operational is True:
        status = 'Operational'
    else:
        status = 'Not operational'
    print(f"Status: {status}")
    if station.notes:
        print(f"Notes: {station.notes}")


if __name__ == "__main__":
    print("Space Station Data Validation")
    print("========================================")
    try:
        space_station()
        print("\n========================================")
        bad_station()
    except ValidationError as e:
        for error in e.errors():
            loc = error['loc']
            loc_str = ".".join(str(x) for x in loc)
            print(f"Error for {loc_str}: {error['msg']}")
