from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from enum import Enum


class ContactType(str, Enum):
    radio = "radio"
    visual = "visual"
    physical = "physical"
    telepathic = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(..., min_length=5, max_length=15)
    timestamp: datetime = Field(...)
    location: str = Field(
        ..., min_length=3, max_length=100
    )
    contact_type: ContactType
    signal_strength: float = Field(..., ge=0.0, le=10.0)
    duration_minutes: int = Field(..., ge=1, le=1440)
    witness_count: int = Field(..., ge=1, le=100)
    message_received: str | None = Field(
        default=None, min_length=0, max_length=500
    )
    is_verified: bool = Field(default=False)

    @model_validator(mode='after')
    def validate_alien_contact(self):
        if not self.contact_id.startswith("AC"):
            raise ValidationError("Contact ID must begin with 'AC'")
        if self.contact_type == "physical" and not self.is_verified:
            raise ValidationError("Physical contact must be verified")
        if self.contact_type == "telepathic" and self.witness_count < 3:
            raise ValidationError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if self.signal_strength > 7.0 and not self.message_received:
            raise ValidationError(
                "Strong signal must include received message"
            )
        return self


def main():
    try:
        contact = AlienContact(
            contact_id="AC_2024_001",
            timestamp=datetime.now(),
            location="Area 51, Nevada",
            contact_type="radio",
            signal_strength=8.5,
            duration_minutes=45,
            witness_count=5,
            is_verified=True,
            message_received="Greetings from Zeta Reticuli"
        )
        print(
            "Alien Contact Log Validation\n"
            "======================================\n"
            "Valid contact report:\n",
            f"ID: {contact.contact_id}\n",
            f"Type: {contact.contact_type}\n",
            f"Location: {contact.location}\n",
            f"Signal: {contact.signal_strength}/10\n",
            f"Duration: {contact.duration_minutes} minutes\n",
            f"Witness: {contact.witness_count}\n",
            f"Message: '{contact.message_received}'\n\n"
            "======================================"
        )
    except ValidationError as e:
        print("Expected validation error:\n" + e.errors()[0]["msg"])

    try:
        contact3 = AlienContact(
            contact_id="AC_2024_002",
            timestamp=datetime.now(),
            location="Area 51",
            contact_type="telepathic",
            signal_strength=5.0,
            duration_minutes=30,
            witness_count=1,
            is_verified=True
        )
        print(
            "Alien Contact Log Validation\n"
            "======================================\n"
            "Valid contact report:\n",
            f"ID: {contact3.contact_id}\n",
            f"Type: {contact3.contact_type}\n",
            f"Location: {contact3.location}\n",
            f"Signal: {contact3.signal_strength}/10\n",
            f"Duration: {contact3.duration_minutes} minutes\n",
            f"Witness: {contact3.witness_count}\n",
            f"Message: '{contact3.message_received}'\n\n"
            "======================================"
        )
    except ValidationError as e:
        print("Expected validation error:\n" + e.errors()[0]["msg"])


if __name__ == "__main__":
    main()
