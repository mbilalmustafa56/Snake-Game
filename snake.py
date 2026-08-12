from turtle import Turtle
import time

STARTING_POSITIONS = [
    (0, 0),
    (-20, 0),
    (-40, 0)
]
MOVE_DISTANCE=20
UP=90
DOWN=270
RIGHT=0
LEFT=180

class Snake:

  def __init__(self):
      self.turtles=[]
      self.make_snake()
      


  def make_snake(self):
        for i in STARTING_POSITIONS:
            self.add_turtle(i)

  def add_turtle(self,position):
      t1 = Turtle()
      t1.penup()
      self.turtles.append(t1)
      t1.shape("square")
      t1.color("white")
      t1.goto(position)
      # self.turtles.append(t1)

  def extend(self):
      self.add_turtle(self.turtles[-1].position())


  def reset(self):
      for turtle in self.turtles:
            turtle.goto(1000,1000)
      self.turtles.clear()
      self.make_snake()




  def move(self):
         for num in range(len(self.turtles) - 1, 0, -1):
            new_x = self.turtles[num - 1].xcor()
            newy = self.turtles[num - 1].ycor()
            self.turtles[num].goto(new_x, newy)

         self.turtles[0].forward(MOVE_DISTANCE)


  def left(self):
      if self.turtles[0].heading() != RIGHT:
          self.turtles[0].setheading(LEFT)


  def right(self):
      if self.turtles[0].heading() != LEFT:
          self.turtles[0].setheading(RIGHT)

  def down(self):
      if self.turtles[0].heading() != UP:
          self.turtles[0].setheading(DOWN)


  def up(self):
        if self.turtles[0].heading() != DOWN:
          self.turtles[0].setheading(UP)



