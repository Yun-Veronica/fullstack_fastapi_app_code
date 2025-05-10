#  Highest Response Ratio Next (HRRN)
# Calculates Response Ratio (RR) for all waiting processes.
# The process with the highest RR is executed first.
# Formula:
# RR = (Waiting Time+Burst Time)/Burst Time


def hrrn_scheduling(processes):
    processes.sort(key=lambda x: x[1])  # Sort by arrival time
    time = 0
    completed = []

    while processes:
        # Calculate Response Ratio for all arrived processes
        ready_processes = [p for p in processes if p[1] <= time]
        if not ready_processes:
            time += 1
            continue

        # Select process with highest Response Ratio
        hrr_process = max(ready_processes, key=lambda p: (time - p[1] + p[2]) / p[2])
        processes.remove(hrr_process)
        start_time = time
        time += hrr_process[2]  # Execute the process
        turnaround_time = time - hrr_process[1]
        completed.append((hrr_process[0], turnaround_time))

    avg_turnaround = sum(t for _, t in completed) / len(completed)
    return dict(completed), avg_turnaround


# Example usage

processes = [(1, 0, 4), (2, 1, 8), (3, 3, 2), (4, 10, 6), (5, 12, 5)]  # (PID, Arrival Time, Burst Time)

turnaround, avg_turn = hrrn_scheduling(processes)
print("HRRN Turnaround Times:", turnaround)
print("HRRN Average Turnaround Time:", avg_turn)
