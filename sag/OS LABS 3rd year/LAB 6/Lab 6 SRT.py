# SRT- shortest remaining time
# Shortest Remaining Time (SRT) - Preemptive Shortest Job First
# A process preempts the running process if it has a shorter remaining time.
# The process with the least remaining time is always executed.
# If two processes have the same remaining time, the earlier arrival one runs.

import heapq
def srt_scheduling(processes):
    processes.sort(key=lambda x: x[1])  # Sort by arrival time
    n = len(processes)
    remaining_time = {p[0]: p[2] for p in processes}  # Process ID -> Burst Time
    time = 0
    complete = 0
    waiting_time = {p[0]: 0 for p in processes}
    turnaround_time = {}
    ready_queue = []
    i = 0  # To track incoming processes
    while complete < n:
        while i < n and processes[i][1] <= time:  # Add to queue if arrived
            heapq.heappush(ready_queue, (remaining_time[processes[i][0]], processes[i][1], processes[i][0]))  # (Remaining Time, Arrival Time, ID)
            i += 1
        if ready_queue:
            rt, at, pid = heapq.heappop(ready_queue)
            remaining_time[pid] -= 1
            if remaining_time[pid] == 0:  # Process completed
                complete += 1
                turnaround_time[pid] = time + 1 - at
            else:
                heapq.heappush(ready_queue, (remaining_time[pid], at, pid))  # Reinsert with updated time

            waiting_time[pid] = time - at - (processes[pid-1][2] - remaining_time[pid])  # WT = Time spent in queue
        time += 1

    avg_turnaround = sum(turnaround_time.values()) / n
    return turnaround_time, avg_turnaround

# Example usage
processes = [(1, 0, 4), (2, 1, 8), (3, 3, 2), (4, 10, 6), (5, 12, 5)]  # (PID, Arrival Time, Burst Time)
turnaround, avg_turn = srt_scheduling(processes)
print("SRT Turnaround Times:", turnaround)
print("SRT Average Turnaround Time:", avg_turn)
