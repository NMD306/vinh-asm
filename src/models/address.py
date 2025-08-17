from dataclasses import dataclass

@dataclass(slots=True)
class Address:
    street: str
    city: str
    country: str
    postcode: str
