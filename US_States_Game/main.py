import turtle
import pandas as pd

screen = turtle.Screen()
screen.title("U.S. STATES GAME")
df = pd.read_csv("50_states.csv")

image = "blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)

game_on = True


lost = turtle.Turtle()
lost.penup()
lost.hideturtle()

guessed_states = []
all_states = df["state"].tolist()
while game_on:
    answer_state = screen.textinput(title = f"{len(guessed_states)}/50 States Correct", prompt="What's the name of another state?").title()
    if answer_state in all_states and answer_state not in guessed_states:
        guessed_states.append(answer_state)
        state_data = df[df.state == answer_state]
        lost.goto(state_data.x.item(), state_data.y.item())
        lost.write(answer_state)
        if len(guessed_states) == 50:
            game_on = False
    if answer_state == "Exit":
        missing_states = [state for state in all_states if state not in guessed_states]
        new_data = pd.DataFrame(missing_states)
        new_data.to_csv("states_to_learn.csv")
        break
screen.exitonclick()