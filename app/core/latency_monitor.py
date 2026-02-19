import threading
import time
from app.api.metrics import average_latency
from app.core.rollback import rollback

THRESHOLD = 1.5

def monitor_loop():
    while True:
        if average_latency() > THRESHOLD:
            rollback()
        time.sleep(5)

def start_monitor():
    t = threading.Thread(target=monitor_loop, daemon=True)
    t.start()
