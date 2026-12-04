import time
from turtle import Screen
from player import Player, FINISH_LINE_Y, STARTING_POSITION
from car_manager import CarManager, STARTING_MOVE_DISTANCE
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white")
screen.title("Turtle Frogger!")
screen.tracer(0)

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()

screen.listen()
screen.onkeypress(player.go_up, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    car_manager.create_car()
    car_manager.move_cars()

# Detect when the turtle collides with a car and stop the game when this happens

    for car in car_manager.all_cars:
        if car.distance(player) < 20:
            game_is_on = False
            scoreboard.game_over()

# Detect when the turtle player has reached the top edge of the screen

    for car in car_manager.all_cars:
        if player.ycor() > FINISH_LINE_Y:
            player.goto(STARTING_POSITION)
            car_manager.level_up()
            scoreboard.level_score()

screen.exitonclick()