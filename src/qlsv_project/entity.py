from dataclasses import dataclass
from datetime import date


@dataclass
class Class:
    id: int
    name: str


@dataclass
class Student:
    id: int
    name: str
    birthday: date
    phone_number: str  # Lose leading 0 if set to int
    class_id: int


@dataclass
class Teacher:
    id: int
    name: str
    birthday: date
    phone_number: str
    head_of_class_id: int
