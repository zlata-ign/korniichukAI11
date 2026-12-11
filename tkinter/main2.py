import tkinter as tk
import random
window = tk.Tk()
window.title('Random project')
window.geometry('800x700')
window.resizable(width=False, height=False)

window.config(background="#D9ABDB")

def clic():
    print(f'Кнопка была нажата')
    welcome_label.config(text='Кнопка была нажата')

welcome_label = tk.Label(window, text='Random project')

welcome_label.config(background="#7DA3DD",
              foreground="white",
              font=("Arial", 26, "bold"),
              padx=60,
              pady=10)
welcome_label.pack()

welcome_label = tk.Label(window, text='',
              foreground="white",
              background="#DB8FA9",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10)
welcome_label.pack()

text_button = tk.Button(window, text='Нажать')

window.config(background="#EABFDB")
text_button.config(background="#9C94E4",
              foreground="white",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10,
              command=clic)
text_button.pack(pady=10)

def clic():
    print(f'')
    welcome_label.config(text='')

text_button = tk.Button(window, text='Нажать')

window.config(background="#EABFDB")
text_button.config(background="#9C94E4",
              foreground="white",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10,
              command=clic)
text_button.pack(pady=10)


def randoms():
    random_num = random.randint(1,200)
    print(f'выпало число: {random_num}')
    num_label.config(text=(random_num))
    colors = ["#D1B6E1", "#A3AFE1", "#E4CEA2", "#E1A8A8", "#DE9DB2", "#A5E2B5", "#A7D7DC"]
    random_colors = random.choice(colors)
    print(f'выпал цвет: {random_colors}')
    window.config(background=random_colors)
    


num_label = tk.Label(window, text='',
              foreground="white",
              background="#DB8FA9",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10)
num_label.pack()


text_button = tk.Button(window, text='Нажать')

window.config(background="#EABFDB")
text_button.config(background="#9C94E4",
              foreground="white",
              font=("Times New Roman", 26, "bold"),
              padx=60,
              pady=10,
              command=randoms)
text_button.pack(pady=10)

window.mainloop()