from flask import flask
from snake import Snake
from turtle import Screen
import time
from Food import Food
from Scoreboard import Scoreboard

app=flask(__name__)


screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)


Snake = Snake()
food = Food()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(Snake.left, "Left")
screen.onkey(Snake.right, "Right")
screen.onkey(Snake.up,"Up")
screen.onkey(Snake.down, "Down")
game_is_on = True
while game_is_on:
 screen.update()
 time.sleep(0.1)
 Snake.move()

#  checking the collision with food
 if Snake.turtles[0].distance(food) < 15:
  food.refresh()
  Snake.extend()
  scoreboard.increase_score()

 #  checking the collision with the walls
 if Snake.turtles[0].xcor()>280 or Snake.turtles[0].xcor()<-280 or Snake.turtles[0].ycor()>280 or Snake.turtles[0].ycor()<-280:
  scoreboard.add_highscore()
  Snake.reset()

  #  checking the collision with the walls
 for segment in Snake.turtles[1:]:
  if Snake.turtles[0].distance(segment)<10:
    scoreboard.add_highscore()
    Snake.reset() 



screen.exitonclick()
