def get_input():
    """
    Takes input from the user for:
    - number of processes
    - number of resources
    - available resources
    - max matrix
    - allocation matrix

    Returns:
        available, max_need, allocation
    """

    n = int(input("Enter number of processes: "))
    m = int(input("Enter number of resource types: "))

    print("\nEnter Available Resources (space separated):")
    available = list(map(int, input().split()))

    print("\nEnter Max Matrix:")
    max_need = []
    for i in range(n):
        row = list(map(int, input(f"P{i}: ").split()))
        max_need.append(row)

    print("\nEnter Allocation Matrix:")
    allocation = []
    for i in range(n):
        row = list(map(int, input(f"P{i}: ").split()))
        allocation.append(row)

    return available, max_need, allocation
