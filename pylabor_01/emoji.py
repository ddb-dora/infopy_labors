import turtle

# yellow circle
turtle.begin_fill()
turtle.color("yellow")
turtle.circle(80)
turtle.end_fill()

# moving for the mouth
turtle.up()
turtle.left(90)
turtle.forward(30)
turtle.right(90)
turtle.down()

# mouth
turtle.color("black")
turtle.width(8)
turtle.circle(50, 50)

turtle.right(180)
turtle.circle(-50, 100)

turtle.right(180)
turtle.circle(50, 50)

# eyes move
turtle.up()
turtle.left(90)
turtle.forward(90)
turtle.left(90)
turtle.forward(30)
turtle.down()

# eyes
turtle.begin_fill()
turtle.circle(7)
turtle.end_fill()

turtle.up()
turtle.backward(60)
turtle.down()

turtle.begin_fill()
turtle.circle(7)
turtle.end_fill()



# end
turtle.done()
