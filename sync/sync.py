import time
import os
import requests
import sys

GATEWAY_URL = os.environ.get("GATEWAY_URL", "http://gateway:8010")
OBSERVER_URL = os.environ.get("OBSERVER_URL", "http://observer:8020")

print(f"Starting Sync Bridge: {GATEWAY_URL} -> {OBSERVER_URL}", flush=True)

while True:
    try:
        # Fetch snapshot
        r = requests.get(f"{GATEWAY_URL}/snapshot?limit=100", timeout=5)
        if r.status_code == 200:
            data = r.json()
            events = data.get("events", [])
            if events:
                # Push to observer
                r2 = requests.post(f"{OBSERVER_URL}/ingest", json=data, timeout=5)
                if r2.status_code in (200, 202):
                    # print(f"Synced {len(events)} events", flush=True)
                    pass
                else:
                    print(f"Observer ingest failed: {r2.status_code}", flush=True)
        else:
             print(f"Gateway fetch failed: {r.status_code}", flush=True)
    except Exception as e:
        print(f"Sync error: {e}", flush=True)
    
    time.sleep(2)
