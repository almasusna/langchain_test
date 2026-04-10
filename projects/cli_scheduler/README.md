# Beginner: CLI Appointment Scheduler

# Task

Build a terminal chatbot that manages appointments in memory (or a JSON file). The agent should handle natural language like "book me a dentist appointment next Tuesday at 3pm," check for conflicts, and confirm or suggest alternatives. Focus on: tool creation, agent loops, and time parsing.

# 

Appointments format

```json
{
  "appointments": [
    {
      "id": "a1b2c3",
      "title": "Dentist",
      "date": "2026-04-04",
      "time": "09:00",
      "duration": 30,
      "location": "123 Main St",
      "notes": "",
      "status": "scheduled"
    }
  ]
}
```

# Notes on building AI Agent

- Trickiest part is to design database based on functional requirements and

# Agent's algorithm

1.
