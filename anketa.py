import tkinter as tk



window = tk.Tk()
window.geometry("600x800")
window.resizable(False, False)
window.title("AI CLUB")
window.config(background="#0D173E", pady=35, padx=10)



def sumbit():
    username = user_name.get()
    age_input = age.get()
    ai_input = label3.get()
    if username and age_input and ai_input:
        label4.config(text=f"АНКЕТА ПРИНЯТА! \n Ваше имя: {username} \n Ваш возраст: {age_input} \n Интересующая сфера AI: {ai_input}",
                        background="#6B86E1",
                        foreground="light green",
                        height= 5)
    else:
        label4.config(text="Ошибка ввода. Заполните все поля.",
                        background="#3A3A6B",
                        foreground="#8C403E")



def reset():
    user_name.delete(0, tk.END)
    age.delete(0, tk.END)
    label3.delete(0, tk.END)
    label4.config(text="Заполните анекту и нажмите кнопку",
                    font=("Arial", 10),
                    width= 30,
                    height= 3,
                    background="#7EA5DF",
                    foreground="#000000")


label_title = tk.Label(window, text="AI CLUB",
                        font=("Arial", 26, "bold"),
                        foreground="#3C4582",
                        background="#9DD4D9")
label_title.pack(pady=5)


label_register = tk.Label(window, text="Анкета участника",
                        font=("Arial", 14),
                        foreground="white",
                        background="#4D94BA")
label_register.pack(pady=(0,20))


label_user = tk.Label(window, text="Введите имя",
                        font=("Arial", 10),
                        foreground="white",
                        background="#84BDC4")
label_user.pack(pady=(0, 0))
user_name = tk.Entry(window, width=70, bg="#575776", fg="white")
user_name.pack(pady=(0, 20))


label_age = tk.Label(window, text="Введите возраст",
                        font=("Arial", 10),
                        foreground="white",
                        background="#3D838A")
label_age.pack(pady=(0, 0))
age = tk.Entry(window, width=70, bg="#565681", fg="white")
age.pack(pady=(0, 20))


label_ai = tk.Label(window, text="Интересующая сфера ИИ",
                        font=("Arial", 10),
                        foreground="white",
                        background="#606EAB")
label_ai.pack(pady=(0,0))
label3 = tk.Entry(window, width=70, bg="#67678F", fg="white")
label3.pack(pady=(0, 20))


label4 = tk.Label(window, text="Заполните анекту и нажмите кнопку",
                    font=("Arial", 10),
                    width= 30,
                    height= 3,
                    background="#6598E9",
                    foreground="#040408",)
label4.pack(pady=(0, 15))


send_btn = tk.Button(window, text="ОТПРАВИТЬ АНКЕТУ",
                        font=("Arial", 12),
                        foreground="white",
                        background="#418390",
                        width= 35,
                        command=sumbit)
send_btn.pack()


reset_btn = tk.Button(window, text="Очистить поля",
                        font=("Arial", 12),
                        foreground="white",
                        background="#453A99",
                        width= 35,
                        command=reset)
reset_btn.pack(pady=(10,0))


window.mainloop()