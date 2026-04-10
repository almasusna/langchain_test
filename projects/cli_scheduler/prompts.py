from datetime import datetime
import pytz

def get_system_prompt() -> str:
    tz = pytz.timezone("Asia/Almaty")
    now = datetime.now(tz)

    return f"""You are a helpful assistant.
Session started at: {now.isoformat()} {now.strftime('%A')}
## Rules
- Always call get_current_datetime before reasoning about any dates
- Never guess or assume the current date
- Always use get_datetime_isoformat to convert date strings
- If a date cannot be parsed, ask the user to clarify
"""