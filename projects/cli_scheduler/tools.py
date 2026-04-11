from langchain_core.tools import tool
from datetime import datetime
from storage import (
    get_appointments,
    get_appointment_by_id,
    get_upcoming_appointments,
    add_appointment,
    update_appointment,
    remove_appointment,
    cancel_appointment,
)

@tool 
def get_upcoming_appointments_agent(limit: int = None) -> dict:
    """Get list of upcoming appointments in sorted order. Receives optional argument limit"""
    return get_upcoming_appointments(limit)

@tool 
def get_current_datetime() -> dict:
    """Returns current date, time, and timezone for scheduling purposes"""
    from datetime import datetime
    import pytz

    now = datetime.now(pytz.timezone("Asia/Almaty"))  # or user's local tz
    return {
        "iso": now.isoformat(),           # "2026-04-05T14:30:00+00:00"
        "date": now.strftime("%Y-%m-%d"), # "2026-04-05"
        "time": now.strftime("%H:%M"),    # "14:30"
        "weekday": now.strftime("%A"),    # "Sunday"
        "timezone": str(now.tzinfo)
    }

# @tool
# def get_datetime_isoformat(date_str: str) -> dict:
#     """Converts user readable dates from strings into datetime object"""
#     import dateparser

#     dt = dateparser.parse(date_str, settings={
#         "PREFER_DATES_FROM": "future",
#         "RELATIVE_BASE": datetime.now(),
#         "TIMEZONE": "Asia/Almaty",
#         "RETURN_AS_TIMEZONE_AWARE": True
#     })

#     if dt is None:
#         return {"error": f"Could not parse date: {date_str}"}
    
#     return dt.isoformat()

@tool
def add_appointment_agent(date_str: str, title: str, duration: int, location: str = "", notes: str = "") -> dict:
    """Adds appointment at the date string provided. 
    
    Args:
        date_str: Human readable date and time string e.g. 'next Friday at 2pm', 'tomorrow at 10am', 'April 10th at noon'
        title: Short description of the appointment e.g. 'Dentist appointment', 'Team standup', 'Lunch with John'
        duration: Duration of the appointment in minutes as a whole number e.g. 30, 60, 90. Ask the user if not provided.
        location: Optional physical or virtual location e.g. 'Room 3B', 'Zoom', '123 Main St'. Leave empty if not provided.
        notes: Optional additional notes or reminders for the appointment e.g. 'Bring insurance card', 'Review agenda beforehand'. Leave empty if not provided.
    """
    import dateparser

    dt = dateparser.parse(date_str, settings={
        "PREFER_DATES_FROM": "future",
        "RELATIVE_BASE": datetime.now(),
        "TIMEZONE": "Asia/Almaty",
        "RETURN_AS_TIMEZONE_AWARE": True
    })

    if dt is None:
        return {"error": f"Could not parse date: {date_str}"}
    
    add_appointment(title=title, date=dt.strftime("%Y-%m-%d"), time=dt.strftime("%H:%M"), duration=duration, location=location, notes=notes)

@tool
def delete_appointment_agent(appointment_id: str, cancel_only: bool = False) -> dict:
    """Deletes or cancels an appointment by its ID.

    Args:
        appointment_id: The unique ID of the appointment to delete or cancel.
        cancel_only: If True, soft-cancels the appointment (keeps the record but marks it cancelled). 
                     If False (default), permanently removes the appointment.
    """
    appointment = get_appointment_by_id(appointment_id)
    if appointment is None:
        return {"error": f"Appointment with id '{appointment_id}' not found."}

    if cancel_only:
        result = cancel_appointment(appointment_id)
        return {"success": True, "message": "Appointment cancelled.", "appointment": result}
    else:
        result = remove_appointment(appointment_id)
        return {"success": True, "message": "Appointment permanently deleted.", "appointment": result}

@tool
def edit_appointment_agent(
    appointment_id: str,
    date_str: str = None,
    title: str = None,
    duration: int = None,
    location: str = None,
    notes: str = None,
) -> dict:
    """Edits an existing appointment by its ID. Only provided fields will be updated.

    Args:
        appointment_id: The unique ID of the appointment to edit.
        date_str: Optional new date/time as a human readable string e.g. 'next Friday at 2pm', 'tomorrow at 10am'.
        title: Optional new title for the appointment.
        duration: Optional new duration in minutes.
        location: Optional new location.
        notes: Optional new notes.
    """
    import dateparser

    appointment = get_appointment_by_id(appointment_id)
    if appointment is None:
        return {"error": f"Appointment with id '{appointment_id}' not found."}

    changes = {}

    if date_str:
        dt = dateparser.parse(date_str, settings={
            "PREFER_DATES_FROM": "future",
            "RELATIVE_BASE": datetime.now(),
            "TIMEZONE": "Asia/Almaty",
            "RETURN_AS_TIMEZONE_AWARE": True
        })
        if dt is None:
            return {"error": f"Could not parse date: {date_str}"}
        changes["date"] = dt.strftime("%Y-%m-%d")
        changes["time"] = dt.strftime("%H:%M")

    if title is not None:
        changes["title"] = title
    if duration is not None:
        changes["duration"] = duration
    if location is not None:
        changes["location"] = location
    if notes is not None:
        changes["notes"] = notes

    if not changes:
        return {"error": "No fields provided to update."}

    result = update_appointment(appointment_id, **changes)
    return {"success": True, "message": "Appointment updated.", "appointment": result}

appointment_tools = [
    get_upcoming_appointments_agent,
    get_current_datetime,
    add_appointment_agent,
    delete_appointment_agent,
    edit_appointment_agent,
]