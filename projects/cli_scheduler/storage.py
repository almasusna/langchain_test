import os
import json
import secrets
from datetime import datetime

dir_path = os.path.dirname(os.path.realpath(__file__))
file_path = os.path.join(dir_path, 'data', 'appointments.json')

with open('./data/appointments.json', 'r') as data:
    text = data.read()
    appointments = json.loads(text)
    
# print(appointments)


#----------------------Helpers------------------------

def _save(db: dict) -> None:
    with open(file_path, 'w') as f:
        json.dump(db, f, indent=2)

def _load() -> None:
    with open(file_path, 'r') as f:
        return json.load(f)

def _generate_id() -> str:
    return secrets.token_hex(4)

#---------------------Read-----------------------------

def get_appointments(date: str = None) -> dict:
    """
    Return all appointments, or only those that match the date provided YYYY-MM-DD
    """

    appointments = _load()["appointments"]
    if date:
        return [a for a in appointments if a["date"] == date]
    return appointments

def get_appointment_by_id(id: str) -> dict:
    """
    Return an appointment with matching id
    """

    appointments = _load()["appointments"]
    return next((a for a in appointments if a["id"] == id), None)


def get_upcoming_appointments(limit: int = None) -> list:
    """
    Get list of upcoming appointments in sorted order. Receives optional argument limit
    """
    appointments = _load()["appointments"]

    upcoming = sorted(
        [
            a for a in appointments if datetime.fromisoformat(f"{a["date"]}T{a["time"]}") > datetime.now() 
            and a["status"] != "cancelled"
        ],
        key = lambda a: datetime.fromisoformat(f"{a["date"]}T{a["time"]}")
    )

    return upcoming[:limit] if limit else upcoming

#--------------------Write---------------------------------

def add_appointment(
    title: str,
    date: str,
    time: str,
    duration: int,
    location: str = "",
    notes: str = "",
) -> dict:
    """
    Add a new appointment. Returns the created appointment dict.
 
    Args:
        title:    e.g. "Dentist"
        date:     "YYYY-MM-DD"
        time:     "HH:MM" (24-hour)
        duration: length in minutes
        location: optional
        notes:    optional
    """
    if not all([title, date, time, duration]):
        raise ValueError("title, date, time, and duration are required.")
 
    db = _load()
 
    appointment = {
        "id":        _generate_id(),
        "title":     title,
        "date":      date,
        "time":      time,
        "duration":  duration,
        "location":  location,
        "notes":     notes,
        "status":    "scheduled",
        "created_at": datetime.now().isoformat(),
    }
 
    db["appointments"].append(appointment)
    _save(db)
    return appointment

def update_appointment(id: str, **changes) -> dict:
    """
    Update fields on an existing appointment by ID.
    Protected fields (id, created_at) are silently ignored.
 
    Example:
        update_appointment("a1b2c3d4", title="GP Visit", status="completed")
    """
    db = _load()
    appointments = db["appointments"]
    appt = next((a for a in appointments if a["id"] == id), None)

    if appt is None:
        raise ValueError(f"Appointment with id {id} not found!")
    
    for key in ("id", "created_at"):
        changes.pop(key, None)

    appt.update(changes)
    appt["updated_at"] = datetime.now().isoformat()

    _save(db)
    return appt

def remove_appointment(id: str) -> dict:
    """
    Permanently delete an appointment. Returns the removed record.
    """
    db = _load()
    index = next((i for i, a in enumerate(db["appointments"]) if a["id"] == id), None)
 
    if index is None:
        raise ValueError(f"Appointment '{id}' not found.")
 
    removed = db["appointments"].pop(index)
    _save(db)
    return removed
 
def cancel_appointment(id: str) -> dict:
    """
    Soft-cancel an appointment (sets status to "cancelled", keeps the record).
    """
    return update_appointment(id, status="cancelled")


if __name__ == "__main__":
    # Add
    appt = add_appointment(
        title="Dentist",
        date="2026-04-10",
        time="09:00",
        duration=30,
        location="123 Main St",
    )
    print("Added:", appt)
 
    # Get by date
    print("On 2026-04-10:", get_appointments("2026-04-10"))
 
    # Update
    updated = update_appointment(appt["id"], notes="Bring insurance card")
    print("Updated:", updated)
 
    # Upcoming
    print("Upcoming:", get_upcoming_appointments(limit=5))
 
    # Cancel
    cancel_appointment(appt["id"])
    print("Cancelled:", get_appointment_by_id(appt["id"]))
 
    # Remove
    remove_appointment(appt["id"])
    print("After removal:", get_appointments())