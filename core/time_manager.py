
# SEAM - Time Manager

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


class TimeManager:

    def __init__(self, timezone="Asia/Kolkata"):
        self.timezone = ZoneInfo(timezone)

    # Get current local date and time
    def get_now(self):
        return datetime.now(self.timezone)

    # Get complete time context
    def get_time_context(self):

        now = self.get_now()

        return {
            "date": now.strftime("%d %B %Y"),
            "time": now.strftime("%I:%M %p"),
            "day": now.strftime("%A"),
            "timezone": str(self.timezone),
            "period": self.get_period(now)
        }

    # Determine time of day
    def get_period(self, now=None):

        if now is None:
            now = self.get_now()

        hour = now.hour

        if 5 <= hour < 12:
            return "Morning"
        elif 12 <= hour < 17:
            return "Afternoon"
        elif 17 <= hour < 21:
            return "Evening"
        else:
            return "Night"

    # Calculate time remaining until an event
    def time_until(self, event_time):

        now = self.get_now()

        difference = event_time - now

        return difference.total_seconds()

    # Generate natural time context
    def get_relative_time(self, event_time):

        seconds = self.time_until(event_time)

        if seconds < 0:
            return "The event has already passed."

        minutes = round(seconds / 60)

        if minutes < 1:
            return "In less than a minute."
        elif minutes < 60:
            return f"In approximately {minutes} minutes."
        elif minutes < 1440:
            hours = round(minutes / 60)
            return f"In approximately {hours} hours."
        else:
            days = seconds / 86400

            if days < 2:
                return "Tomorrow."
            elif days < 3:
                return "The day after tomorrow."

            return f"In approximately {round(days)} days."
