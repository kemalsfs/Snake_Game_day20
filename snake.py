from turtle import Turtle


class Snake:
    def __init__(self):
        self.pieces = []

    def add_piece(self, x_cor, y_cor, direction):
        new_piece = Turtle(shape="square")
        new_piece.color("white")
        new_piece.penup()
        new_piece.setposition(x_cor, y_cor)
        new_piece.setheading(direction)
        self.pieces.append(new_piece)

    def create_body(self):
        self.add_piece(x_cor=-10, y_cor=0, direction=0)
        self.add_piece(x_cor=-30, y_cor=0, direction=0)
        self.add_piece(x_cor=-50, y_cor=0, direction=0)

    def move(self):
        for piece in range(len(self.pieces) - 1, 0, -1):
            x_cord = self.pieces[piece - 1].xcor()
            y_cord = self.pieces[piece - 1].ycor()
            self.pieces[piece].goto(x_cord, y_cord)
        self.pieces[0].forward(20)

    def up(self):
        self.pieces[0].setheading(90)

    def down(self):
        self.pieces[0].setheading(270)

    def left(self):
        self.pieces[0].setheading(180)

    def right(self):
        self.pieces[0].setheading(0)
