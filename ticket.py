import json
from datetime import datetime

FILE = "tickets.json"

def create_ticket(summary, description, severity):
    try:
        with open(FILE) as f:
            tickets = json.load(f)
    except:
        tickets = []

    ticket = {
        "id": len(tickets) + 1,
        "summary": summary,
        "severity": severity,
        "status": "OPEN",
        "created_at": datetime.utcnow().isoformat(),
        "description": description
    }

    tickets.append(ticket)

    with open(FILE, "w") as f:
        json.dump(tickets, f, indent=2)

    return ticket
