import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()

screen.setup(800, 600)
screen.title("Turtle Crossing Game")
screen.bgcolor("white")
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(player.move_up, "Up")
screen.onkey(player.move_down, "Down")
# screen.listen(player.move_left, "Left") # it doesn't function as expected so it commented out.
screen.onkey(player.move_right, "Right")

game_is_on = True
while game_is_on:
    screen.update()
    time.sleep(0.1)

    car_manager.create_car()
    car_manager.move_cars()

    # Detect collision with cars
    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            scoreboard.start()

    # Increase the speed when the player reaches the opposite wall successfully
    if player.finish_line():
        player.start_position()
        car_manager.increase_speed()
        scoreboard.increase_level()






screen.exitonclick()