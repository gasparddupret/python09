from enum import Enum
from pydantic import BaseModel, Field, model_validator, ValidationError
from datetime import datetime
from typing import Optional
from typing_extensions import Self


class ContactType(Enum):
    RADIO = 'radio'
    VISUAL = 'visual'
    PHYSICAL = 'physical'
    TELEPATHIC = 'telepathic'


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0, le=10)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: Optional[str] = Field(max_length=500)
    is_verified: bool = False

    @model_validator(mode='after')
    def ac(self) -> Self:
        if self.contact_id.startswith('AC'):
            return self
        else:
            raise ValueError("Alien contact should start with 'AC'")

    @model_validator(mode='after')
    def is_believable(self) -> Self:
        contact = self.contact_type.value
        verified = self.is_verified
        witness = self.witness_count

        if contact == 'physical':
            if verified is True:
                return self
            else:
                raise ValueError(f'{contact} contact type must be verified')
        elif contact == 'telepathic':
            if witness >= 3:
                return self
            else:
                raise ValueError(f'{contact} contact type must include \
at least 3 witnesses')
        else:
            return self

    @model_validator(mode='after')
    def message(self) -> Self:
        signal = self.signal_strength
        msg = self.message_received
        if signal > 7:
            if msg is None:
                raise ValueError(f'Strong signal ({signal}) \
must include a message received')
            else:
                return self
        else:
            return self


data = {
    'contact_id': 'AC_001',
    'timestamp': '2032-04-23T10:20:30.400+02:30',
    'location': 'in space',
    'contact_type': 'telepathic',
    'signal_strength': 7.8,
    'duration_minutes': 1440,
    'witness_count': 5,
    'message_received': 'plz end the python piscine',
    'is_verified': False
}


def alien() -> None:
    try:
        contact = AlienContact(**data)
        print(f'ID: {contact.contact_id}')
        print(f"Type: {contact.contact_type.value}")
        print(f"Location: {contact.location}")
        print(f"Signal: {contact.signal_strength}/10")
        print(f"Duration: {contact.duration_minutes} minutes")
        print(f"Witnesses: {contact.witness_count}")
        if contact.message_received:
            print(f"Message: {contact.message_received}")
    except ValidationError as e:
        for error in e.errors():
            loc = error['loc']
            loc_str = ".".join(str(x) for x in loc)
            if loc_str:
                print(f"Error - {loc_str}: {error['msg']}")
            else:
                print(f"Error - {error['msg']} ")


if __name__ == "__main__":
    print("Alien Contact Log Validation")
    print("======================================")
    print("Valid contact report:")
    alien()
    data['witness_count'] = 1
    print("\n======================================")
    print("Expected Validation Error:")
    alien()
