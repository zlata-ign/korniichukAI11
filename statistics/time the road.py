# import statistics

# def time_road():
#     times = []
#     for i in range(10):
#         t = int(input(F"Время дороги за день {i+1}: "))
#         times.append(t)

#         mean_time = sum(times)
#         median_time = statistics.median(times)

#         print(f"Среднее время: {mean_time}")
#         print(f"Медиана: {median_time}")
# time_road()

import statistics
def sleep_time():
    time  = [8.5, 4.0, 9.0, 5.5, 8.0, 3.5, 7.5, 9.5, 4.5, 8.0]
    sleep = statistics.mean(time)
    print(f"Среднее время сна: {sleep}")
    if 7 <= sleep <=9:
        print("Хвататет сна")
    else:
        print("Cна недостаточно")
        statistics.variance(time)
        print(f"Дисперсия сна: {sleep}")
sleep_time()