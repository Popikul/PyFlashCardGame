from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"

def change_card():
    english_translation = random_word["English"]
    card_canvas.itemconfig(tcc_id, text=english_translation, fill="white")
    card_canvas.itemconfig(lcc_id, text="English", fill="white")
    card_canvas.itemconfig(canvas_image, image=english_background)

def on_button_press():
    global random_word
    random_word = random.choice(df_dict)
    french_translation = random_word["French"]
    card_canvas.itemconfig(tcc_id, text=french_translation, fill="black")
    card_canvas.itemconfig(lcc_id, text="French", fill="black")
    card_canvas.itemconfig(canvas_image, image=french_background)

    global after_id
    after_id = window.after(3000, change_card)

def delete_current_word():
    global df_dict, random_word
    df_dict = [word for word in df_dict if word != random_word]
    pandas.DataFrame(df_dict).to_csv("data/french_words.csv", index=False)
    #calls this function soo I don't have to associate 2 functions to the same button
    on_button_press()


data = pandas.read_csv("data/french_words.csv")
df = pandas.DataFrame(data)
df_dict = df.to_dict(orient="records")
print(df_dict)
random_word = random.choice(df_dict)

window = Tk()
window.title("Flash Cards")
window.config(background=BACKGROUND_COLOR, padx=50, pady=50)

french_background = PhotoImage(file="images/card_front.png")
english_background = PhotoImage(file="images/card_back.png")
right_button_image = PhotoImage(file="images/right.png")
wrong_button_image = PhotoImage(file="images/wrong.png")

card_canvas = Canvas(window, width=800, height=526, bg=BACKGROUND_COLOR, borderwidth=0, highlightthickness=0)
canvas_image = card_canvas.create_image(400, 263, image=french_background)
lcc_id = card_canvas.create_text(400, 150, text="French", font=("Arial", 40, "italic"))
tcc_id = card_canvas.create_text(400, 263, text=random_word["French"], font=("Arial", 60, "bold"))
card_canvas.grid(row=0, column=0, columnspan=2)

wrong_button = Button(image=wrong_button_image, bd=0, highlightthickness=0,activebackground=BACKGROUND_COLOR,
                      command=on_button_press)
wrong_button.grid(row=1, column=0)

right_button = Button(image=right_button_image, bd=0, highlightthickness=0, activebackground=BACKGROUND_COLOR,
                      command=delete_current_word)
right_button.grid(row=1,column=1)

after_id = window.after(3000, change_card)

window.mainloop()

