import heapq


def min_cost_to_connect_cables(cables):
    if len(cables) <= 1:     # Якщо кабелів 0 або 1 — витрат немає
        return 0

    heapq.heapify(cables)    # Перетворюємо список в мін-купу

    total_cost = 0

    while len(cables) > 1:     # Поки не залишиться один кабель
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        heapq.heappush(cables, cost)

    return total_cost



if __name__ == "__main__":
    cables = [1, 32, 4, 6, 1]
    result = min_cost_to_connect_cables(cables)
    print("Мінімальні витрати на з'єднання:", result)
