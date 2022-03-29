# Set up
import turtle 
box=turtle.Screen()
bob=turtle.Turtle()
bob.shape("arrow")
bob.color("black")
bob.penup()
bob.pensize(25)

def left_side(): #Left side of the character
    bob.goto(-60, 120)
    bob.pendown()
    bob.right(90)
    bob.forward(140)
    for me in range(10):
        bob.right(5)
        bob.forward(10)
    bob.penup()
    
def right_side(): #Right side of the character    
    bob.goto(40, 120)
    bob.left(50)
    bob.pendown()
    bob.forward(200)
    bob.left(90)
    bob.forward(10)
    for me in range(12):
        bob.left(6)
        bob.forward(11)

#Using the functions        
left_side()
right_side()
box.exitonclick()