# Deadlock Detection and Recovery Simulation using Banker's Algorithm

def is_safe(processes, avail, max_need, alloc):
    n = len(processes)
    m = len(avail)

    # Calculate need matrix
    need = [[max_need[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
    finish = [False] * n
    safe_seq = []
    work = avail.copy()

    while len(safe_seq) < n:
        found = False
        for i in range(n):
            if not finish[i]:
                if all(need[i][j] <= work[j] for j in range(m)):
                    for j in range(m):
                        work[j] += alloc[i][j]
                    safe_seq.append(processes[i])
                    finish[i] = True
                    found = True
        if not found:
            return False, safe_seq  # Unsafe state
    return True, safe_seq


def recover_from_deadlock(processes, avail, max_need, alloc):
    print("\nDeadlock detected! Starting recovery...")
    # Try preempting one process at a time
    for i in range(len(processes)):
        temp_alloc = [row[:] for row in alloc]
        temp_avail = avail.copy()
        # Preempt process i
        for j in range(len(avail)):
            temp_avail[j] += temp_alloc[i][j]
            temp_alloc[i][j] = 0

        safe, seq = is_safe(processes, temp_avail, max_need, temp_alloc)
        if safe:
            print(f"Recovery successful by preempting Process {processes[i]}")
            print("New Safe Sequence:", " → ".join(seq))
            return
    print("Recovery failed — system remains in deadlock.")


# ---------------- MAIN PROGRAM ----------------
if __name__ == "__main__":
    print("----- Deadlock Detection & Recovery Simulation -----")
    n = int(input("Enter number of processes: "))
    m = int(input("Enter number of resource types: "))

    processes = [f'P{i}' for i in range(n)]

    print("\nEnter Allocation Matrix:")
    alloc = [[int(x) for x in input(f"P{i}: ").split()] for i in range(n)]

    print("\nEnter Maximum Matrix:")
    max_need = [[int(x) for x in input(f"P{i}: ").split()] for i in range(n)]

    print("\nEnter Available Resources:")
    avail = [int(x) for x in input().split()]

    safe, seq = is_safe(processes, avail, max_need, alloc)

    if safe:
        print("\nThe system is in a SAFE state.")
        print("Safe Sequence:", " → ".join(seq))
    else:
        print("\nThe system is in an UNSAFE (DEADLOCK) state.")
        recover_from_deadlock(processes, avail, max_need, alloc)
