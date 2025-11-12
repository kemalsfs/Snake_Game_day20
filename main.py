import time
from turtle import Screen
from snake import Snake

screen = Screen()
screen.bgcolor("black")
screen.title("The Snake Game")
screen.setup(width=600, height=600)
screen.tracer(0)
is_game_on = True

snake = Snake()
snake.create_body()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

while is_game_on:
    screen.update()
    time.sleep(0.2)
    snake.move()


screen.exitonclick()
