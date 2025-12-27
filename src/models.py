from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime
from eralchemy2 import render_er

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "user"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    favorite_planets = relationship("FavoritePlanet", back_populates="user")
    favorite_people = relationship("FavoritePeople", back_populates="user")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email
        }
    asdasd
    asd

    asd
    asd
    d
    a
    ads
    dsa

    da
    sd
    a
    sd
    a
    sd
    as
    d
    as
    d
class Planet(db.Model):
    __tablename__ = "planet"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    climate: Mapped[str] = mapped_column(String(80))
    population: Mapped[str] = mapped_column(String(80))

    favorites = relationship("FavoritePlanet", back_populates="planet")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "population": self.population
        }


class People(db.Model):
    __tablename__ = "people"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(80), nullable=False)
    gender: Mapped[str] = mapped_column(String(20))
    height: Mapped[str] = mapped_column(String(20))

    favorites = relationship("FavoritePeople", back_populates="people")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "gender": self.gender,
            "height": self.height
        }


class FavoritePlanet(db.Model):
    __tablename__ = "favorite_planet"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    planet_id: Mapped[int] = mapped_column(ForeignKey("planet.id"))

    user = relationship("User", back_populates="favorite_planets")
    planet = relationship("Planet", back_populates="favorites")


class FavoritePeople(db.Model):
    __tablename__ = "favorite_people"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("user.id"))
    people_id: Mapped[int] = mapped_column(ForeignKey("people.id"))

    user = relationship("User", back_populates="favorite_people")
    people = relationship("People", back_populates="favorites")
if __name__ == "__main__":
    render_er(db.Model, "diagram.png")
