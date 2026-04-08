def bankers_algorithm(available, max_need, allocation):
    """
    Banker’s Algorithm to check system safety.
    Returns:
        (True, safe_sequence)  -> if system is in SAFE state
        (False, [])            -> if system is in UNSAFE state
    """

    n = len(allocation)      # Number of processes
    m = len(available)       # Number of resource types

    # Step 1: Calculate Need matrix
    need = []
    for i in range(n):
        row = []
        for j in range(m):
            row.append(max_need[i][j] - allocation[i][j])
        need.append(row)

    # Step 2: Initialize Work and Finish
    work = available.copy()
    finish = [False] * n
    safe_sequence = []

    # Step 3: Safety Algorithm
    while len(safe_sequence) < n:
        found = False

        for i in range(n):
            if not finish[i]:
                # Check if Need[i] <= Work
                can_allocate = True
                for j in range(m):
                    if need[i][j] > work[j]:
                        can_allocate = False
                        break

                if can_allocate:
                    # Step 4: Allocate and release resources
                    for j in range(m):
                        work[j] += allocation[i][j]

                    finish[i] = True
                    safe_sequence.append(f"P{i}")
                    found = True

        if not found:
            break

    # Step 5: Final Result
    if len(safe_sequence) == n:
        return True, safe_sequence
    else:
        return False, []
