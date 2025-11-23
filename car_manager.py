from turtle import Turtle
import random

COLORS = ["orange", "pink", "red", "green", "yellow", "blue", "magenta", "cyan"]
STARTING_DISTANCE = 5
STARTING_VELOCITY = 5

class CarManager:
    def __init__(self):
       self.all_cars = []
       self.car_speed = STARTING_DISTANCE

    def create_car(self):
        """creates a list of cars"""
        random_chance = random.randint(1, 4)
        if random_chance == 1:
            new_cars = Turtle("square")
            new_cars.color(random.choice(COLORS))
            new_cars.penup()
            new_cars.shapesize(stretch_wid=1, stretch_len=2)
            random_y = random.randint(-370,370)
            new_cars.goto(400, random_y)
            self.all_cars.append(new_cars)

    def move_cars(self):
        """moves the cars"""
        for car in self.all_cars:
            car.backward(self.car_speed)

    def increase_speed(self):
        """increase the speed of the cars"""
        self.car_speed += STARTING_VELOCITY