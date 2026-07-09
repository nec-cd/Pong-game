from turtle import Turtle

class Paddle(Turtle):
    def __init__(self, xposition):
        super().__init__()
        self.xposition=xposition
        self.create_paddle()

    def create_paddle(self):
        self.penup()
        self.shape("square")
        self.color("white")
        self.turtlesize(stretch_wid=5, stretch_len=1)
        self.goto(self.xposition,0)

    def up(self):
        new_ycor= self.ycor() + 20
        self.goto(self.xposition,new_ycor)

    def down(self):
        new_ycor = self.ycor() - 20
        self.goto(self.xposition, new_ycor)