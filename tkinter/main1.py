import tkinter as tk
window = tk.Tk()
window.title('09.12.2026')
window.geometry('800x700')
welcome_label = tk.Label(window, text='09.12.2026')
welcome_label.pack()

window.config(background="#ABD9DB")

def clic():
    print(f'Кнопка была нажата')
    welcome_label.config(text='Кнопка была нажата')

welcome_label.config(background="#7DA3DD",
              foreground="white",
              font=("Arial", 26, "bold"),
              padx=60,
              pady=10)

welcome_label = tk.Label(window, text='Корнийчук Злата')
welcome_label.pack()
window.config(background="#ABBDDB")
welcome_label.config(background="#AB85C8",
              foreground="white",
              font=("Arial", 28, "bold"),
              padx=60,
              pady=10)

welcome_label = tk.Label(window, text='ИИ 11/9')
welcome_label.pack()
window.config(background="#9DE3E3")
welcome_label.config(background="#DB8FA9",
              foreground="white",
              font=("Arial", 31, "bold"),
              padx=60,
              pady=10)

welcome_label = tk.Label(window, text='',
              foreground="white",
              background="#DB8FA9",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10)
welcome_label.pack()

text_button = tk.Button(window, text='Нажать')

window.config(background="#83D0C8")
text_button.config(background="#DB8FA9",
              foreground="white",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10,
              command=clic)
text_button.pack(pady=10)

def clic():
    print(f'Среда')
    kill_label.config(text='Среда')

kill_label = tk.Label(window, text='',
              foreground="white",
              background="#DB8FA9",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10)
kill_label.pack()

text_button = tk.Button(window, text='Нажать')

window.config(background="#83D0C8")
text_button.config(background="#DB8FA9",
              foreground="white",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10,
              command=clic)
text_button.pack(pady=10)

def clic():
    print(f'')
    kill_label.config(text='')

text_button = tk.Button(window, text='Нажать')

window.config(background="#83D0C8")
text_button.config(background="#DB8FA9",
              foreground="white",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10,
              command=clic)
text_button.pack(pady=10)

window.mainloop()