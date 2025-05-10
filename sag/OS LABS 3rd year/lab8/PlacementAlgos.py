# These algorithms are used to allocate memory blocks to processes in memory management.
# Given a list of memory blocks and process sizes, the goal is to allocate a memory block to a process.
# First Fit:
# Start from the first memory block and allocate the first block that is large enough for the process.
#
# Next Fit:
# Similar to First Fit, but it starts from where the last allocation was made, rather than always starting at the beginning.
#
# Best Fit:
# Choose the smallest memory block that is large enough to fit the process. This minimizes wasted space but can leave many small unused gaps.
#
# Worst Fit:
# Choose the largest memory block to allocate the process. This might leave large unused gaps, but the idea is to avoid the problem of small gaps being left over.

def first_fit(memory_blocks, processes):
    allocations = [-1] * len(processes)

    for i in range(len(processes)):
        for j in range(len(memory_blocks)):
            if memory_blocks[j] >= processes[i]:
                allocations[i] = j
                memory_blocks[j] -= processes[i]
                break

    return allocations

def next_fit(memory_blocks, processes):
    allocations = [-1] * len(processes)
    last_allocated = 0

    for i in range(len(processes)):
        start = last_allocated
        while True:
            if memory_blocks[last_allocated] >= processes[i]:
                allocations[i] = last_allocated
                memory_blocks[last_allocated] -= processes[i]
                last_allocated = last_allocated % len(memory_blocks)
                break
            last_allocated = (last_allocated + 1) % len(memory_blocks)
            if last_allocated == start:
                break

    return allocations

def best_fit(memory_blocks, processes):
    allocations = [-1] * len(processes)

    for i in range(len(processes)):
        best_idx = -1
        best_fit = float('inf')
        for j in range(len(memory_blocks)):
            if memory_blocks[j] >= processes[i] and memory_blocks[j] - processes[i] < best_fit:
                best_fit = memory_blocks[j] - processes[i]
                best_idx = j
        if best_idx != -1:
            allocations[i] = best_idx
            memory_blocks[best_idx] -= processes[i]

    return allocations

def worst_fit(memory_blocks, processes):
    allocations = [-1] * len(processes)

    for i in range(len(processes)):
        worst_idx = -1
        worst_fit = -float('inf')
        for j in range(len(memory_blocks)):
            if memory_blocks[j] >= processes[i] and memory_blocks[j] - processes[i] > worst_fit:
                worst_fit = memory_blocks[j] - processes[i]
                worst_idx = j
        if worst_idx != -1:
            allocations[i] = worst_idx
            memory_blocks[worst_idx] -= processes[i]

    return allocations

memory_blocks = [20, 40, 60, 20, 60, 40, 20, 40]
processes = [40, 20, 10]

print("First Fit:")
alloc_first_fit = first_fit(memory_blocks.copy(), processes)
print("Allocations:", alloc_first_fit)

print("Next Fit:")
alloc_next_fit = next_fit(memory_blocks.copy(), processes)
print("Allocations:", alloc_next_fit)

print("Best Fit:")
alloc_best_fit = best_fit(memory_blocks.copy(), processes)
print("Allocations:", alloc_best_fit)

print("Worst Fit:")
alloc_worst_fit = worst_fit(memory_blocks.copy(), processes)
print("Allocations:", alloc_worst_fit)

