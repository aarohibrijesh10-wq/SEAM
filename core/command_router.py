
# SEAM - Command Router

class CommandRouter:

    def __init__(self):
        self.commands = {
            "time": self.get_time,
            "help": self.get_help,
            "clear": self.clear_screen,
        }

    def route(self, message):

        command = message.lower().strip()

        if command in self.commands:
            return self.commands[command]()

        return None

    def get_time(self):
        from datetime import datetime
        return datetime.now().strftime("%I:%M %p")

    def get_help(self):
        return (
            "SEAM COMMANDS\n"
            "--------------------\n"
            "time  - Display current time\n"
            "help  - Display available commands\n"
            "clear - Clear the terminal"
        )

    def clear_screen(self):
        return "__CLEAR__"
