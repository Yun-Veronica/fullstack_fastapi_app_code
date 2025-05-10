# Feedback Queue (q = 2ⁱ)
# Uses a dynamic quantum (2ⁱ), increasing as the process moves down.
# If a process doesn’t complete, it moves to the next queue with double the time quantum.
from collections import deque

def feedback_q2i(processes):
    processes.sort(key=lambda x: x[1])  # Sort by arrival time
    queues = [deque() for _ in range(10)]  # 10 levels
    time = 0
    turnaround_times = {}
    while processes or any(queues):
        # Move new arrivals to first queue
        while processes and processes[0][1] <= time:
            queues[0].append((*processes.pop(0), 0))  # (PID, AT, BT, Level)
        for i in range(10):
            if queues[i]:
                pid, at, bt, level = queues[i].popleft()
                quantum = 2**level
                execute_time = min(bt, quantum)
                time += execute_time
                bt -= execute_time
                if bt > 0:
                    queues[min(level + 1, 9)].append((pid, at, bt, level + 1))  # Move down a level
                else:
                    turnaround_times[pid] = time - at  # Completion time - Arrival time
                break  # Execute one process per cycle
        else:
            time += 1  # If no process is available, advance time
    avg_turnaround = sum(turnaround_times.values()) / len(turnaround_times)
    return turnaround_times, avg_turnaround

# Example usage
processes = [(1, 0, 4), (2, 1, 8), (3, 3, 2), (4, 10, 6), (5, 12, 5)]  # (PID, Arrival Time, Burst Time)
turnaround, avg_turn = feedback_q2i(processes)
print("Feedback q=2ⁱ Turnaround Times:", turnaround)
print("Feedback q=2ⁱ Average Turnaround Time:", avg_turn)
