import json
from datetime import datetime

LOG_FILE = "logs.json"

def generate_log(module_name, event_type, payload):

    log = {
        "module": module_name,
        "event": event_type,
        "timestamp": datetime.now().isoformat(),
        "data": payload
    }

    try:
        with open(LOG_FILE, "a") as file:
            file.write(json.dumps(log) + "\n")

        return log

    except Exception as e:
        return {"error": str(e)}