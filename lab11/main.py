import matplotlib
matplotlib.use('Agg') # Чтобы графики сохранялись без открытия окон
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

# Создаем папку для графиков
charts = Path("charts")
charts.mkdir(exist_ok=True)

# Задание 1. Посещения библиотеки
days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.figure(figsize=(8, 5))
plt.plot(days, visitors, marker='o', linestyle='-', color='blue')
plt.title("Посещения библиотеки за неделю")
plt.xlabel("День недели")
plt.ylabel("Посетители, чел.")
plt.grid(True)
plt.savefig(charts / "01_library.png")
plt.close()

# Задание 2. Выбор факультативов
courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(courses, students, color='green')
ax.bar_label(bars) # Числа над столбцами
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40) # Ось Y от 0 до 40
fig.savefig(charts / "02_courses.png")
plt.close(fig)

# Задание 3. Время на дорогу
travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])

plt.figure(figsize=(8, 5))
plt.hist(travel_minutes, bins=6, color='orange', edgecolor='black')
plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин")
plt.ylabel("Число студентов")
plt.grid(axis='y') # Только горизонтальная сетка
plt.savefig(charts / "03_travel_time.png")
plt.close()

# Задание 4. Подготовка и тест
study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.figure(figsize=(8, 5))
plt.scatter(study_hours, test_score, s=70, alpha=0.7, color='red')
plt.title("Подготовка и результат теста")
plt.xlabel("Подготовка, часы")
plt.ylabel("Баллы")
plt.grid(True)
plt.savefig(charts / "04_study_score.png")
plt.close()

# Задание 5. Две панели
fig, axes = plt.subplots(1, 2, figsize=(12, 4))

# Левая панель (линия)
axes[0].plot(days, visitors, marker='o', color='blue')
axes[0].set_title("Посещения библиотеки")
axes[0].set_xlabel("День недели")
axes[0].set_ylabel("Посетители, чел.")
axes[0].grid(True)

# Правая панель (столбцы)
bars2 = axes[1].bar(courses, students, color='green')
axes[1].bar_label(bars2)
axes[1].set_title("Запись на факультативы")
axes[1].set_xlabel("Факультатив")
axes[1].set_ylabel("Студенты, чел.")
axes[1].set_ylim(0, 40)

fig.suptitle("Данные студенческого кампуса")
fig.tight_layout() # Чтобы заголовки не наезжали друг на друга
fig.savefig(charts / "05_two_panels.png")
plt.close(fig)

print("Все графики успешно построены и сохранены в папку charts!")
