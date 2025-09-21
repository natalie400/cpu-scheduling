"""
SJF (Non-preemptive) 
Input lines: PID  Arrival  Burst
"""

def read_processes():
    n = int(input("Enter number of processes: "))
    print("Enter: PID  Arrival  Burst")
    procs = []
    for _ in range(n):
        pid, at, bt = input().split()
        procs.append({"pid": pid, "arrival": int(at), "burst": int(bt)})
    return procs

def sjf_nonpreemptive(procs):
    # Sort by arrival then PID just for stability
    procs = sorted(procs, key=lambda p: (p["arrival"], p["pid"]))
    n = len(procs)
    used = [False] * n
    time = 0
    done = 0

    completion = {}
    first_start = {}

    while done < n:
        # Pick among arrived: smallest burst
        idx = -1
        best = None
        for i, p in enumerate(procs):
            if not used[i] and p["arrival"] <= time:
                if best is None or p["burst"] < best["burst"]:
                    best, idx = p, i

        if idx == -1:
            # CPU idle → jump to next arrival
            next_arr = min(p["arrival"] for i, p in enumerate(procs) if not used[i])
            time = next_arr
            continue

        p = procs[idx]
        if p["pid"] not in first_start:
            first_start[p["pid"]] = time
        time += p["burst"]
        completion[p["pid"]] = time
        used[idx] = True
        done += 1

    # Metrics
    metrics = {}
    total_w = total_t = 0
    for p in procs:
        ct = completion[p["pid"]]
        tat = ct - p["arrival"]
        wt  = tat - p["burst"]
        metrics[p["pid"]] = {"arrival": p["arrival"], "burst": p["burst"], "wait": wt, "tat": tat}
        total_w += wt; total_t += tat

    # Print
    print("\nPID  Arr  Burst  Wait  TAT")
    for p in procs:
        m = metrics[p["pid"]]
        print(f"{p['pid']:3}  {m['arrival']:3}  {m['burst']:5}  {m['wait']:4}  {m['tat']:3}")
    print(f"\nAvg Waiting = {total_w/len(procs):.2f}")
    print(f"Avg TAT     = {total_t/len(procs):.2f}")

if __name__ == "__main__":
    procs = read_processes()
    sjf_nonpreemptive(procs)
