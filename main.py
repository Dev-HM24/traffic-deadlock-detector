from bankers import bankers_algorithm
from input_data import get_input


def main():
    print("======================================")
    print("   DEADLOCK AVOIDANCE SYSTEM (SPOS)   ")
    print("     Using Banker's Algorithm         ")
    print("======================================\n")

    # Get input from user
    available, max_need, allocation = get_input()

    # Run Banker's Algorithm
    safe, sequence = bankers_algorithm(available, max_need, allocation)

    # Display result
    if safe:
        print("\nSystem is in SAFE state")
        print("Safe Sequence:", " -> ".join(sequence))
    else:
        print("\nSystem is in UNSAFE state")
        print("Deadlock avoided by denying resource allocation")


if __name__ == "__main__":
    main()
