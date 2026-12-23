import tkinter as tk

import random



window = tk.Tk()

window.title('Камень Ножницы Бумага')

window.geometry('800x700')

window.config(background="#B4DCDE")





welcome_label = tk.Label(window, text='Камень, ножницы, бумага')

welcome_label.config(background="#7DA3DD", foreground="#111D30",

                    font=("Arial", 26, "bold"),

                    padx=60, pady=10)

welcome_label.pack()





info_label = tk.Label(window, text='Выбери свой ход:')

info_label.config(background="#AB85C8",

                    foreground="#29212F",

                    font=("Arial", 18, "bold"),

                    padx=30, pady=8)

info_label.pack(pady=10)





result_label = tk.Label(window, text='Противник ждёт твой ход...')

result_label.config(background="#E4CDDF",

                    foreground="black",

                    font=("Arial", 18, "bold"),

                    padx=40, pady=15)

result_label.pack(pady=15)





score_label = tk.Label(window, text='Счёт: Ты 0 — Бот 0')

score_label.config(background="#B4DCDE", foreground="black",

                   font=("Arial", 16, "bold"))

score_label.pack(pady=5)





streak_frame = tk.Frame(window, background="#B4DCDE")

streak_frame.pack(pady=2)



streak_label = tk.Label(streak_frame, text='Серия побед: 0')

streak_label.config(background="#B4DCDE", foreground="#4A2C5A",

                    font=("Arial", 14, "bold"),

                    padx=15)

streak_label.pack(side=tk.LEFT)



best_label = tk.Label(streak_frame, text='Лучшая серия: 0')

best_label.config(background="#B4DCDE", foreground="#5A2C3A",

                  font=("Arial", 14, "bold"),

                  padx=15)

best_label.pack(side=tk.LEFT)





rules_label = tk.Label(window, text='Камень бьёт ножницы · Ножницы бьют бумагу · Бумага бьёт камень')

rules_label.config(background="#B4DCDE", foreground="#333333",

                   font=("Arial", 12))

rules_label.pack(pady=5)



options = ["камень", "ножницы", "бумага"]

player_score = 0

bot_score = 0

streak = 0

best_streak = 0





phrases_win = ["Повезло!", "Ещё разок?", "Неплохо!", "Ты в ударе!"]

phrases_lose = ["Реванш?", "Не сдавайся!", "Бот в форме!", "Попробуй ещё!"]

phrases_draw = ["Ничья!", "Одинаково!", "Синхронно!", "Равный ход!"]





def who_wins(player, bot):

    global player_score

    global bot_score

    global streak

    global best_streak



    if player == bot:

        result_label.config(text=f"Ты: {player}\nБот: {bot}\nНичья — {random.choice(phrases_draw)}",

            background="#E4CDDF")

        

    elif player == "камень" and bot == "ножницы":

        player_score += 1

        streak += 1

        result_label.config(text=f"Ты: {player}\nБот: {bot}\nТы победил! {random.choice(phrases_win)}",

            background="#C6E8C6")

        

    elif player == "ножницы" and bot == "бумага":

        player_score += 1

        streak += 1

        result_label.config(text=f"Ты: {player}\nБот: {bot}\nТы победил! {random.choice(phrases_win)}",

            background="#C6E8C6")

        

    elif player == "бумага" and bot == "камень":

        player_score += 1

        streak += 1

        result_label.config(text=f"Ты: {player}\nБот: {bot}\nТы победил! {random.choice(phrases_win)}",

            background="#C6E8C6")

        

    else:

        bot_score += 1

        streak = 0

        result_label.config(text=f"Ты: {player}\nБот: {bot}\nБот победил — {random.choice(phrases_lose)}",

            background="#F0C4C4")



    if streak > best_streak:

        best_streak = streak



    score_label.config(text=f"Счёт: Ты {player_score} — Бот {bot_score}")

    streak_label.config(text=f"Серия побед: {streak}")

    best_label.config(text=f"Лучшая серия: {best_streak}")



    if player_score > bot_score:

        score_label.config(background="#C6E8C6")

    elif bot_score > player_score:

        score_label.config(background="#F0C4C4")

    else:

        score_label.config(background="#B4DCDE")





def clic(player_choice):

    bot_choice = random.choice(options)

    print(f'Ты: {player_choice} | Бот: {bot_choice}')

    who_wins(player_choice, bot_choice)





button_frame = tk.Frame(window, background="#B4DCDE")

button_frame.pack(pady=20)





def on_rock_click():

    clic("камень")





rock_button = tk.Button(button_frame, text="Камень",

                        background="#9BA7E1", foreground="#21284D",

                        font=("Arial", 18, "bold"),

                        padx=20, pady=10,

                        command=on_rock_click)

rock_button.pack(side=tk.LEFT, padx=10)





def on_scissors_click():

    clic("ножницы")





scissors_button = tk.Button(button_frame, text="Ножницы",

                            background="#F0BDEA", foreground="#452641",

                            font=("Arial", 18, "bold"),

                            padx=20, pady=10,

                            command=on_scissors_click)

scissors_button.pack(side=tk.LEFT, padx=10)





def on_paper_click():

    clic("бумага")





paper_button = tk.Button(button_frame, text="Бумага",

                        background="#8ACBB4", foreground="#204538",

                        font=("Arial", 18, "bold"),

                        padx=20, pady=10,

                        command=on_paper_click)

paper_button.pack(side=tk.LEFT, padx=10)





def reset():

    global player_score

    global bot_score

    global streak

    global best_streak



    player_score = 0

    bot_score = 0

    streak = 0

    best_streak = 0

    score_label.config(text='Счёт: Ты 0 — Бот 0', background="#B4DCDE")

    streak_label.config(text='Серия побед: 0')

    best_label.config(text='Лучшая серия: 0')

    result_label.config(text='Бот ждёт твой ход...', background="#E4CDDF")





reset_btn = tk.Button(window, text='Сбросить счёт',

                        background="#AC4040", foreground="#401313",

                        font=("Arial", 14, "bold"),

                        padx=5, pady=5,

                        command=reset)

reset_btn.pack(pady=10)



window.mainloop()