class Process:
    def __init__(self, pid, state="Ready"):
        self.pid = pid
        self.state = state
        self.waiting_for = None  # Resource it's blocked for

    def set_state(self, new_state, resource=None):
        self.state = new_state
        self.waiting_for = resource

    def __repr__(self):
        return f"P{self.pid}: {self.state}" + (f" ({self.waiting_for})" if self.waiting_for else "")


class ProcessManager:
    def __init__(self, process_list):
        self.processes = {p: Process(p) for p in process_list}
        self.timeline = []

    def update_state(self, time, pid, new_state, resource=None):
        self.processes[pid].set_state(new_state, resource)
        self.timeline.append((time, {p: str(self.processes[p]) for p in sorted(self.processes)}))

    def print_timeline(self):
        print("Time | " + " | ".join([f"P{p}" for p in sorted(self.processes)]))
        print("-" * 50)
        for time, states in self.timeline:
            print(f"{time:<4} | " + " | ".join([states[p] for p in sorted(states)]))


# Инициализация процессов
manager = ProcessManager([1, 3, 5, 7, 8])

# Обработка событий по временной шкале
manager.update_state(5, 1, "Blocked", "Disk3")  # P1 читает с диска → Blocked
manager.update_state(15, 5, "Ready")  # У P5 истекло время → Ready
manager.update_state(18, 7, "Blocked", "Disk3")  # P7 пишет в диск → Blocked
manager.update_state(20, 3, "Blocked", "Disk2")  # P3 читает с диска → Blocked
manager.update_state(24, 5, "Blocked", "Disk3")  # P5 пишет в диск → Blocked
manager.update_state(28, 5, "Swapped Out")  # P5 выгружается из памяти
manager.update_state(33, 3, "Ready")  # P3 завершает чтение → Ready
manager.update_state(36, 1, "Ready")  # P1 завершает чтение → Ready
manager.update_state(38, 8, "Terminated")  # P8 завершается
manager.update_state(40, 5, "Ready")  # P5 завершает запись → Ready
manager.update_state(44, 5, "Swapped In")  # P5 загружается обратно
manager.update_state(48, 7, "Ready")  # P7 завершает запись → Ready

# Выводим финальную таблицу состояний
manager.print_timeline()



