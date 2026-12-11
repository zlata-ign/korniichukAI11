import datetime
def show_menu():
    print("\n======== SLEEP DIARY ========")
    print("1. Добавь запись")
    print("2. Посмотреть историю")
    print("3. Общая статистика")
    print("4. Статистика за 7 дней")
    print("0. Выход")

def main():
    while True:
        show_menu()
        choice = input("выберите действие:").strip()
        if choice == '1':
            print("Добавление записи")
        elif choice == '2':
            print("Просмотр истории")
        elif choice == '3':
            print("Общая статистика")
        elif choice == '4':
            print("Общая статистика за 7 дней")
        elif choice == '0':
            print("До встречи")
            break
        else:
            print("Нету такого пункта, попробуй еще раз")
main()