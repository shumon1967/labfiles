#!/usr/bin/python3
planets = ["Mercury", "Venus", "Earth", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune"]
ask_planet = input("Which planet from the Sun would you like to know about? ")
ask_planet = int(ask_planet) - 1
print(planets[ask_planet], "is number", ask_planet +1, "from the Sun. ")
