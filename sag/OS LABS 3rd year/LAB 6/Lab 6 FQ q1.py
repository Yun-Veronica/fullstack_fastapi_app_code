# Feedback Queue (q = 1)
# Uses multiple queues with a quantum of 1.
# If a process doesn't complete in 1 time unit, it moves to a lower priority queue.
# The highest priority queue always executes first.

from collections import deque
def feedback_q1(processes):
    processes.sort(key=lambda x: x[1])  # Sort by arrival time
    queue = deque()
    time = 0
    turnaround_times = {}
    while processes or queue:
        # Add new arrivals to queue
        while processes and processes[0][1] <= time:
            queue.append(processes.pop(0))

        if queue:
            pid, at, bt = queue.popleft()
            time += 1
            bt -= 1
            if bt > 0:
                queue.append((pid, at, bt))  # Move to lower priority
            else:
                turnaround_times[pid] = time - at
        else:
            time += 1
    avg_turnaround = sum(turnaround_times.values()) / len(turnaround_times)
    return turnaround_times, avg_turnaround

# Example usage
processes = [(1, 0, 4), (2, 1, 8), (3, 3, 2), (4, 10, 6), (5, 12, 5)]  # (PID, Arrival Time, Burst Time)
turnaround, avg_turn = feedback_q1(processes)
print("Feedback q=1 Turnaround Times:", turnaround)
print("Feedback q=1 Average Turnaround Time:", avg_turn)
