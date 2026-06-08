from dataclasses import dataclass
from datetime import date
from uuid import UUID
from typing import Optional
from datetime import datetime


@dataclass
class FilmWork:
    id: UUID
    title: str
    description: Optional[str] = None
    creation_date: str
    rating: Optional[float] = None
    type: str
    created: datetime = datetime.now()
    modified: datetime = datetime.now()

    def __post_init__(self):
        if isinstance(self.id, str):
            self.id = UUID(self.id)


@dataclass
class Genre:
    id: UUID
    name: str
    description: Optional[str] = None
    created: datetime = datetime.now()
    modified: datetime = datetime.now()

    def __post_init__(self):
        if isinstance(self.id, str):
            self.id = UUID(self.id)


@dataclass
class Person:
    id: UUID
    full_name: str
    created: datetime = datetime.now()
    modified: datetime = datetime.now()

    def __post_init__(self):
        if isinstance(self.id, str):
            self.id = UUID(self.id)


@dataclass
class GenreFilmWork:
    id: UUID
    genre_id: UUID
    film_work_id: UUID
    created: datetime = datetime.now()
    modified: datetime = datetime.now()

    def __post_init__(self):
        if isinstance(self.id, str):
            self.id = UUID(self.id)
        if isinstance(self.genre_id, str):
            self.genre_id = UUID(self.genre_id)
        if isinstance(self.film_work_id, str):
            self.film_work_id = UUID(self.film_work_id)


@dataclass
class PersonFilmWork:
    id: UUID
    person_id: UUID
    film_work_id: UUID
    role: str
    created: datetime = datetime.now()
    modified: datetime = datetime.now()

    def __post_init__(self):
        if isinstance(self.id, str):
            self.id = UUID(self.id)
        if isinstance(self.person_id, str):
            self.person_id = UUID(self.person_id)
        if isinstance(self.film_work_id, str):
            self.film_work_id = UUID(self.film_work_id)