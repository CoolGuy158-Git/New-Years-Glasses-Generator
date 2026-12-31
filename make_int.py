import turtle
len_dis = 15
def make_output(canvas, text):
    screen = turtle.TurtleScreen(canvas)
    pen = turtle.RawTurtle(screen)
    pen.hideturtle()
    pen.penup()
    start_x = -((len(text) - 1) * 65) / 2
    start_y = -50

    pen.goto(start_x, start_y)
    amount = 0
    for num in text:
        amount += 1
        if num in ["0"]:
            pen.write(num, font=("Rajdhani", 100, "bold"))
            x, y = pen.pos()
            pen.penup()
            pen.forward(65-10)
            # draw_bridge(bridge, 65, x, y + 90)
        elif num in ["2", "9", "4"]:
            if amount == 2 or amount == 3: # if it is any of these and its in the center, place it down it up a little
                pen.sety(pen.ycor() - 70)
                x, y = pen.pos()
                pen.write(num, font=("Rajdhani", 160, "bold"))
                pen.penup()
                pen.sety(pen.ycor() + 70)
                pen.forward(105-len_dis)
                # draw_bridge(bridge, 105, x, y + 90)
            else: # Else write normally
                pen.write(num, font=("Rajdhani", 100, "bold"))
                x, y = pen.pos()
                pen.penup()
                pen.forward(65-len_dis)
                # draw_bridge(bridge, 65, x, y + 90)
        elif num in ["5", "6", "3", "8"]: # This almost identical to the one at top but yea use 20
            if amount == 2 or amount == 3: # if it is any of these and its in the center, place it down y 20
                pen.sety(pen.ycor() - 25)
                x, y = pen.pos()
                pen.write(num, font=("Rajdhani", 160, "bold"))
                pen.penup()
                pen.sety(pen.ycor() + 25)
                pen.forward(105-len_dis)
                # draw_bridge(bridge, 105, x, y + 90)
            else: # Else write normally
                pen.write(num, font=("Rajdhani", 100, "bold"))
                x, y = pen.pos()
                pen.penup()
                pen.forward(65-len_dis)
                # draw_bridge(bridge, 65, x, y + 90)
        elif num in ["1", "7"]:
            if amount == 2 or amount == 3: # Ok this is the hard one cuz then we need to put a 0 inside that num and remove whats in it
                pen.sety(pen.ycor() - 25)
                x, y = pen.pos()
                pen.write(num, font=("Rajdhani", 160, "bold"))

                x = pen.xcor()
                y = pen.ycor()

                pen2 = turtle.RawTurtle(screen)
                pen2.hideturtle()
                pen2.speed(0)
                pen2.penup()
                pen2.goto(x + 15, y + 90)
                pen2.setheading(0)

                pen2.color("black", "white")
                pen2.pensize(15)
                pen2.pendown()
                pen2.begin_fill()

                for _ in range(2):
                    pen2.forward(50)
                    pen2.left(90)
                    pen2.forward(60)
                    pen2.left(90)

                pen2.end_fill()
                pen2.penup()

                pen.penup()
                pen.sety(pen.ycor() + 25)
                pen.forward(80-len_dis)
                # draw_bridge(bridge, 80, x, y + 90)
            else:
                pen.write(num, font=("Rajdhani", 100, "bold"))
                x, y = pen.pos()
                pen.penup()
                pen.forward(65-len_dis)
                # draw_bridge(bridge, 65, x, y + 90)
        else:
            pen.write(num, font=("Rajdhani", 100, "bold"))
            x, y = pen.pos()
            pen.penup()
            pen.forward(65-len_dis)
            # draw_bridge(bridge, 65, x, y + 90)

    pen.goto(start_x, start_y-40)
    pen.pensize(10)
    pen.pendown()
    pen.setheading(0)
    pen.forward(200)
    pen.setheading(-25)
    pen.forward(25)

    pen.penup()

    pen.goto(start_x, pen.ycor() - 25)
    pen.pendown()
    pen.setheading(0)
    pen.forward(200)
    pen.setheading(-25)
    pen.forward(25)