import time
from collections import deque

latencies = deque(maxlen=100)

def record(start):
    latencies.append(time.time() - start)

def average_latency():
    if not latencies:
        return 0
    return sum(latencies) / len(latencies)
