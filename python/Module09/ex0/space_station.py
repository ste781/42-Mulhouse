from pydantic import BaseModel, Field, ValidationError
from datetime import datetime
from typing import Optional


class SpaceStation(BaseModel):
    station_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(..., min_length=1, max_length=50)
    crew_size: int = Field(..., ge=1, le=20)
    power_level: float = Field(..., ge=0.0, le=100.0)
    oxygen_level: float = Field(..., ge=0.0, le=100.0)
    last_maintenance: datetime = Field(...)
    is_operational: bool = Field(default=True)
    notes: Optional[str] = Field(default=None, min_length=0, max_length=200)


def print_spacestation(spacestation):
    print("Space Station Data Validation")
    print("========================================")
    print("Valid station created:")
    print("ID:", spacestation.station_id)
    print("Name:", spacestation.name)
    print("Crew:", spacestation.crew_size, "people")
    print(f"Power: {spacestation.power_level}%")
    print(f"Oxygen: {spacestation.oxygen_level}%")
    if spacestation.is_operational:
        print("Status: Operational")
    print("\n========================================")


def main():
    try:
        test = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=6,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2021-12-05",
            is_operational=True
        )
        print_spacestation(test)
    except ValidationError as e:
        print("Expected validation error:\n" + e.errors()[0]["msg"])
    try:
        invalidate_test = SpaceStation(
            station_id="ISS001",
            name="International Space Station",
            crew_size=200,
            power_level=85.5,
            oxygen_level=92.3,
            last_maintenance="2021-12-05",
            is_operational=True
        )
        print_spacestation(invalidate_test)
    except ValidationError as e:
        print("Expected validation error:\n" + e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
