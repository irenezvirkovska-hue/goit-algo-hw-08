# Завдання 3
# Знайти мінімальні витрати на об'єднання мережевих кабелів за допомогою купи

import heapq

def min_cost_to_connect_cables(cables):
    # якщо кабелів 0 або 1, нічого з'єднувати не треба
    if len(cables) <= 1:
        return 0

    # перетворюємо список у мін-купу
    heapq.heapify(cables)

    total_cost = 0

    # поки не залишиться один кабель
    while len(cables) > 1:
        # беремо два найкоротші кабелі
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        # вартість їх з'єднання
        cost = first + second

        # додаємо до загальної вартості
        total_cost += cost

        # повертаємо новий кабель назад у купу
        heapq.heappush(cables, cost)

    return total_cost


# перевірка
cables = [4, 3, 2, 6]
result = min_cost_to_connect_cables(cables)

print("Мінімальні витрати:", result)