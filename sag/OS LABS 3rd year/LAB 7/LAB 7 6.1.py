import numpy as np

available = np.array([2, 1, 0, 0])  # Available Resources

# Allocation Matrix (C)
allocation = np.array([
    [0, 0, 1, 1],  # P1
    [2, 0, 0, 1],  # P2
    [0, 1, 2, 0]   # P3
])

# Maximum Demand Matrix (M)
maximum = np.array([
    [2, 0, 2, 1],  # P1
    [3, 1, 1, 2],  # P2
    [2, 2, 2, 0]   # P3
])

# Calculate Need Matrix (M - C)
need = maximum - allocation

# Function to check if system is in a safe state
def is_safe(available, allocation, need):
    num_processes = len(need)
    work = available.copy()
    finish = np.zeros(num_processes, dtype=bool)
    safe_sequence = []
    while len(safe_sequence) < num_processes:
        allocated = False
        for i in range(num_processes):
            if not finish[i] and all(need[i] <= work):  # Check if process can execute
                work += allocation[i]  # Release resources
                safe_sequence.append(f"P{i+1}")
                finish[i] = True
                allocated = True
                break
        if not allocated:  # No process could execute, unsafe state
            return False, []
    return True, safe_sequence

safe, sequence = is_safe(available, allocation, need)
if safe:
    print("System is in a SAFE state.")
    print("Safe Sequence:", " → ".join(sequence))
else:
    print("System is in an UNSAFE state (Deadlock detected!).")
