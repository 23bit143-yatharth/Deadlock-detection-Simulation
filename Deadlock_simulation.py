# Deadlock Detection and Recovery Simulation using Banker's Algorithm

def is_safe(processes, avail, max_need, alloc):
    n = len(processes)
    m = len(avail)
    need = [[max_need[i][j] - alloc[i][j] for j in range(m)] for i in range(n)]
    finish = [False] * n
    safe_seq = []
    work = avail.copy()

    while len(safe_seq) < n:
        found = False
        for i in range(n):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(m)):
                for j in range(m):
                    work[j] += alloc[i][j]
                finish[i] = True
                safe_seq.append(processes[i])
                found = True
        if not found:
            break

    all_finished = all(finish)
    return all_finished, safe_seq


def recover_from_deadlock(processes, avail, max_need, alloc):
    print("\nDeadlock detected! Starting recovery...")

    n, m = len(processes), len(avail)

    # Try preempting one process at a time
    for i in range(n):
        temp_alloc = [row[:] for row in alloc]
        temp_avail = avail.copy()
        temp_proc = processes.copy()

        # Preempt process i completely
        for j in range(m):
            temp_avail[j] += temp_alloc[i][j]
            temp_alloc[i][j] = 0

        # Temporarily remove the preempted process
        reduced_procs = temp_proc[:i] + temp_proc[i+1:]
        reduced_alloc = temp_alloc[:i] + temp_alloc[i+1:]
        reduced_max = max_need[:i] + max_need[i+1:]

        safe, seq = is_safe(reduced_procs, temp_avail, reduced_max, reduced_alloc)
        if safe:
            print(f"Recovery successful by preempting Process {processes[i]}")
            print("New Safe Sequence:", " → ".join(seq + [processes[i]]))
            return True

    print("Recovery failed — system remains in deadlock.")
    return False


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
