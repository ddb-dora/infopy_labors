import turtle

turtle.up()
turtle.backward(10)
turtle.down()

# body back
turtle.color("black")
turtle.width(10)

turtle.begin_fill()
turtle.forward(20)
turtle.left(90)
turtle.forward(80)
turtle.left(90)
turtle.forward(20)
turtle.left(90)
turtle.forward(80)
turtle.end_fill()
turtle.left(90)

turtle.forward(10)
turtle.right(90)
turtle.forward(90)
turtle.backward(90)
turtle.left(90)

### dots #############################################
turtle.up()
turtle.left(90)
turtle.forward(4)
turtle.right(90)
turtle.down()

# coloring
turtle.color("green")
turtle.begin_fill()
turtle.circle(7)
turtle.end_fill()

# move 
turtle.up()
turtle.left(90)
turtle.forward(24+4)
turtle.right(90)
turtle.down()
# coloring
turtle.color("yellow")
turtle.begin_fill()
turtle.circle(7)
turtle.end_fill()

# move 
turtle.up()
turtle.left(90)
turtle.forward(24+4)
turtle.right(90)
turtle.down()
# coloring
turtle.color("red")
turtle.begin_fill()
turtle.circle(7)
turtle.end_fill()

# back to the down
turtle.up()
turtle.right(90)
turtle.forward(4 + 24 + 4 + 24 + 4)
turtle.down()

# end
turtle.done()
