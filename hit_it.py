from turtle import *

class Sprite(Turtle):
    def __init__(self, x, y, step=10, shape='circle', color='orange'):
        super().__init__()
        self.penup()
        self.speed(0)
        self.goto(x,y)
        self.color(color)
        self.shape(shape)
        self.step=step

    def move_left(self):
        self.goto(self.xcor() -self.step, self.ycor())

    def move_right(self):
        self.goto(self.xcor() +self.step, self.ycor())

    def move_down(self):
        self.goto(self.xcor(), self.ycor() -self.step)

    def move_up(self):
        self.goto(self.xcor(), self.ycor() +self.step)  

    def is_collide(self, sprite):
        dist = self.distance(sprite.xcor(), sprite.ycor())
        if dist < 30:
            return True
        return False
    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.goto(x_start, y_start)
        self.setheading(self.towards(x_end, y_end))
    
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

player = Sprite(0, -150)
enemy1 = Sprite(-130, -70, 10, 'square', 'red')
enemy1.set_move(-130, -70, 130, -70)
enemy2 = Sprite(120, -20, 10, 'square', 'red')
enemy2.set_move(120, -20, -120, -20)
goal = Sprite(0, 100, 10, 'triangle', 'green')
score = Sprite(-200, 200, 0, 'circle' ,'black')
score.hideturtle()
score.write('Ñ÷¸ò: 0', font=('Arial', 18, 'normal'))

screen = player.getscreen()
screen.listen()
screen.onkey(player.move_left, 'Left')
screen.onkey(player.move_right, 'Right')
screen.onkey(player.move_down, 'Down')
screen.onkey(player.move_up, 'Up')

total_score = 0

while total_score < 3:
    if player.is_collide(goal):
        total_score += 1
        score.clear()
        score.write('Ñ÷¸ò: ' + str(total_score), font=('Arial', 18, 'normal'))
        player.goto(0, -150)
    if player.is_collide(enemy1) or player.is_collide(enemy2):
        goal.hideturtle()
    enemy1.make_step()
    enemy2.make_step()

if total_score >= 3:
    enemy1.hideturtle()
    enemy2.hideturtle()