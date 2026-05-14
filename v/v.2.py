import time
import concurrent.futures
import os

# ---------- Класс камня ----------
class Stone:
    def __init__(self, name, power, ghz):
        self.name = name
        self.power = power  # Сила камня
        self.ghz = ghz      # Виртуальные GHz
        self.history = [(power, ghz)]

    def amplify(self):
        # Усиление камня пропорционально виртуальным GHz
        self.power *= 1.25
        self.ghz *= 1.25
        self.history.append((self.power, self.ghz))

# ---------- Виртуальное ядро ----------
class VirtualSpace:
    def __init__(self):
        self.stones = []

    def add_stone(self, stone):
        self.stones.append(stone)

    def combine_stones(self, s1, s2):
        new_name = f"{s1.name}-{s2.name}"
        new_power = s1.power + s2.power
        new_ghz = s1.ghz + s2.ghz
        new_stone = Stone(new_name, new_power, new_ghz)
        self.add_stone(new_stone)
        return new_stone

    def total_power(self):
        return sum(s.power for s in self.stones)

    def total_ghz(self):
        return sum(s.ghz for s in self.stones)

# ---------- Пример вычислительной задачи ----------
def process_task(stone: Stone, data_chunk):
    # Имитация вычислительной работы
    time_to_process = max(0.1, 1.0 / stone.ghz)  # чем больше GHz, тем быстрее
    time.sleep(time_to_process)
    # Возвращаем результат (для примера просто сумма)
    result = sum(data_chunk) * stone.power / 10
    return stone.name, result

# ---------- Основной цикл ----------
def main():
    vs = VirtualSpace()
    vs.add_stone(Stone("Ruby", 10, 1.0))
    vs.add_stone(Stone("Sapphire", 15, 1.5))
    vs.add_stone(Stone("Emerald", 20, 2.0))

    data = list(range(1000))  # Данные для обработки

    cycle = 1
    try:
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print(f"--- Cycle {cycle} ---")

            # Усиление камней
            for stone in vs.stones:
                stone.amplify()
                print(f"{stone.name}: Power={stone.power:.2f}, Virtual GHz={stone.ghz:.2f}")

            # Разбиваем данные на части для камней
            chunks = [data[i::len(vs.stones)] for i in range(len(vs.stones))]

            # Параллельная обработка
            results = []
            with concurrent.futures.ThreadPoolExecutor() as executor:
                futures = [executor.submit(process_task, stone, chunk) for stone, chunk in zip(vs.stones, chunks)]
                for future in concurrent.futures.as_completed(futures):
                    results.append(future.result())

            # Вывод результатов
            total = 0
            for name, res in results:
                print(f"{name} processed chunk -> result: {res:.2f}")
                total += res
            print(f"Total processed value: {total:.2f}")
            print(f"Total Power: {vs.total_power():.2f} | Total Virtual GHz: {vs.total_ghz():.2f}")

            cycle += 1
            time.sleep(2)  # Пауза между циклами

    except KeyboardInterrupt:
        print("\nSimulation stopped by user.")

if __name__ == "__main__":
    main()
