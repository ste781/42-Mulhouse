from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum


class Rank(str, Enum):
    cadet = "cadet"
    officer = "officer"
    lieutenant = "lieutenant"
    captain = "captain"
    commander = "commander"


class CrewMember(BaseModel):
    member_id: str = Field(..., min_length=3, max_length=10)
    name: str = Field(
        ..., min_length=2, max_length=50
    )
    rank: Rank
    age: int = Field(..., ge=18, le=80)
    specialization: str = Field(..., min_length=3, max_length=30)
    years_experience: int = Field(..., ge=0, le=50)
    is_active: bool = Field(default=True)


class SpaceMission(BaseModel):
    mission_id: str = Field(..., min_length=5, max_length=15)
    mission_name: str = Field(..., min_length=3, max_length=100)
    destination: str = Field(..., min_length=3, max_length=50)
    launch_date: datetime = Field(...)
    duration_days: int = Field(..., ge=1, le=3650)
    crew: list[CrewMember] = Field(..., min_length=1, max_length=12)
    mission_status: str = Field(default="planned")
    budget_millions: float = Field(..., ge=1.0, le=10000.0)

    @model_validator(mode='after')
    def start_mission(self):
        if not self.mission_id.startswith("M"):
            raise ValidationError(
                "Mission name don't start with M character's"
            )
        if not any(
            members.rank in (Rank.commander, Rank.captain)
            for members in self.crew
        ):
            raise ValidationError(
                "Mission must have at least one Commander or Captain"
            )
        if self.duration_days > 365:
            if not sum([
                1 if crew.years_experience >= 5 else -1
                for crew in self.crew
            ]) >= 0:
                raise ValidationError(
                    "Mission need a minimum 50%% of "
                    "list members has more 5 years"
                )
        if not all(member.is_active for member in self.crew):
            raise ValidationError(
                "Mission's team is not ready (active) for this mission"
            )
        return self


def show_mission(mission):
    print(
        "Space Mission Crew Validation\n"
        "=========================================\n"
        "Valid mission created:\n"
        f"Mission: {mission.mission_name}\n"
        f"ID: {mission.mission_id}\n"
        f"Destination: {mission.destination}\n"
        f"Duration: {mission.duration_days} days\n"
        f"Budget: ${mission.budget_millions}M\n"
        f"Crew size: {len(mission.crew)}\n"
        "Crew members:"
    )
    for crew in mission.crew:
        print(f"- {crew.name} ({crew.rank}) - {crew.specialization}")
    print("\n=========================================")


def main():
    member0 = CrewMember(
        member_id="001",
        name="Sarah Connor",
        rank="commander",
        age=27,
        specialization="Mission Command",
        years_experience=10,
        is_active=True
    )
    member1 = CrewMember(
        member_id="002",
        name="John Smith",
        rank="lieutenant",
        age=34,
        specialization="Navigation",
        years_experience=14,
    )
    member2 = CrewMember(
        member_id="003",
        name="Alice Johnson",
        rank="officer",
        age=56,
        specialization="Engineering",
        years_experience=36,
        is_active=True
    )
    member3 = CrewMember(
        member_id="004",
        name="Jean",
        rank="officer",
        age=45,
        specialization="Win the battle",
        years_experience=25,
        is_active=True
    )
    member4 = CrewMember(
        member_id="005",
        name="Marc",
        rank="lieutenant",
        age=32,
        specialization="Pilot the spaceship",
        years_experience=12
    )
    member5 = CrewMember(
        member_id="006",
        name="Justin",
        rank="cadet",
        age=20,
        specialization="make coffee",
        years_experience=1,
        is_active=True
    )

    list1 = [
        member0,
        member1,
        member2
    ]

    list2 = [
        member3,
        member4,
        member5
    ]
    try:
        mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=list1,
            budget_millions=2500,
        )
        show_mission(mission)
    except ValidationError as e:
        print("Expected validation error:\n" + e.errors()[0]["msg"])
    try:
        Mission = SpaceMission(
            mission_id="M2024_MARS",
            mission_name="Mars Colony Establishment",
            destination="Mars",
            launch_date=datetime.now(),
            duration_days=900,
            crew=list2,
            budget_millions=2500,
        )
        show_mission(Mission)
    except ValidationError as e:
        print("Expected validation error:\n" + e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
