from app import app, db
from models import User, Planet, People

with app.app_context():

    user1 = User(email="user1@example.com", password="1234")
    db.session.add(user1)


    planet1 = Planet(name="Tatooine", climate="arid", population="200000")
    db.session.add(planet1)


    people1 = People(name="Luke Skywalker", gender="male", height="172")
    db.session.add(people1)


    db.session.commit()

    print("Datos de prueba insertados ")
