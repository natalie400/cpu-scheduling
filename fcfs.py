def find_waiting_time(processes, n, burst_time, arrival_time, waiting_time):
    """
    Calculates waiting time for each process using arrival times.
    """
    # Completion time of first process
    service_time = [0] * n
    service_time[0] = arrival_time[0]
    waiting_time[0] = 0

    for i in range(1, n):
        # Start time = completion of previous process
        service_time[i] = service_time[i - 1] + burst_time[i - 1]

        # If the process arrives after the CPU is idle
        if service_time[i] < arrival_time[i]:
            service_time[i] = arrival_time[i]

        # Waiting time = service time - arrival time
        waiting_time[i] = service_time[i] - arrival_time[i]

        if waiting_time[i] < 0:
            waiting_time[i] = 0


def find_turnaround_time(n, burst_time, waiting_time, turnaround_time):
    """
    Calculates turnaround time = burst + waiting
    """
    for i in range(n):
        turnaround_time[i] = burst_time[i] + waiting_time[i]


def find_average_time(processes, n, burst_time, arrival_time):
    """
    Main function to calculate times and display results.
    """
    waiting_time = [0] * n
    turnaround_time = [0] * n

    # Calculate waiting time
    find_waiting_time(processes, n, burst_time, arrival_time, waiting_time)

    # Calculate turnaround time
    find_turnaround_time(n, burst_time, waiting_time, turnaround_time)

    # Totals
    total_wait = 0
    total_tat = 0

    # Print details
    print("\nProcess\tArrival\tBurst\tWaiting\tTurnaround")
    for i in range(n):
        total_wait += waiting_time[i]
        total_tat += turnaround_time[i]
        print(f"P{processes[i]}\t{arrival_time[i]}\t{burst_time[i]}\t{waiting_time[i]}\t{turnaround_time[i]}")

    print(f"\nAverage Waiting Time = {total_wait / n:.2f}")
    print(f"Average Turnaround Time = {total_tat / n:.2f}")


# ---------------- Main ----------------
if __name__ == "__main__":
    n = int(input("Enter number of processes: "))

    processes = []
    burst_time = []
    arrival_time = []

    print("Enter details: PID  ArrivalTime  BurstTime")
    for i in range(n):
        pid, at, bt = input(f"Process {i+1}: ").split()
        processes.append(pid)
        arrival_time.append(int(at))
        burst_time.append(int(bt))

    # Sort processes by arrival time (FCFS rule)
    processes, arrival_time, burst_time = zip(
        *sorted(zip(processes, arrival_time, burst_time), key=lambda x: x[1])
    )

    find_average_time(processes, n, list(burst_time), list(arrival_time))
