
# SEAM - Automatic Memory Manager

import sqlite3
import re
from pathlib import Path


class MemoryManager:

    def __init__(self):
        self.database = Path(__file__).parent / "seam_memory.db"
        self.create_database()

    def create_database(self):

        with sqlite3.connect(self.database) as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS memories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    information TEXT NOT NULL UNIQUE,
                    category TEXT DEFAULT 'general',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save_memory(self, information, category="general"):

        with sqlite3.connect(self.database) as connection:
            connection.execute(
                """
                INSERT OR IGNORE INTO memories (information, category)
                VALUES (?, ?)
                """,
                (information, category)
            )

        return "Memory saved successfully."

    def auto_save(self, message):

        patterns = [
            (r"my name is (.+)", "personal"),
            (r"my favourite project is (.+)", "project"),
            (r"my favorite project is (.+)", "project"),
            (r"i am building (.+)", "project"),
            (r"i'm building (.+)", "project"),
            (r"i am working on (.+)", "project"),
            (r"i'm working on (.+)", "project"),
            (r"i prefer (.+)", "preference"),
            (r"my favourite (.+) is (.+)", "preference"),
            (r"my favorite (.+) is (.+)", "preference"),
            (r"i am learning (.+)", "learning"),
            (r"i'm learning (.+)", "learning"),
            (r"my goal is (.+)", "goal"),
            (r"i want to (.+)", "goal"),
        ]

        message = message.strip()

        for pattern, category in patterns:

            match = re.search(pattern, message, re.IGNORECASE)

            if match:
                information = message.rstrip(".!?")

                self.save_memory(information, category)

                return information

        return None

    def get_memories(self):

        with sqlite3.connect(self.database) as connection:
            cursor = connection.execute(
                "SELECT id, information, category FROM memories"
            )

            return cursor.fetchall()

    def delete_memory(self, memory_id):

        with sqlite3.connect(self.database) as connection:
            connection.execute(
                "DELETE FROM memories WHERE id = ?",
                (memory_id,)
            )

        return "Memory deleted."


    def update_memory(self, memory_id, new_information, category=None):

        with sqlite3.connect(self.database) as connection:

            if category is not None:
                connection.execute(
                    """
                    UPDATE memories
                    SET information = ?, category = ?
                    WHERE id = ?
                    """,
                    (new_information, category, memory_id)
                )
            else:
                connection.execute(
                    """
                    UPDATE memories
                    SET information = ?
                    WHERE id = ?
                    """,
                    (new_information, memory_id)
                )

        return "Memory updated successfully."

    def search_memories(self, query, limit=5):

        stop_words = {
            "what", "is", "my", "the", "a", "an",
            "do", "i", "you", "me", "about",
            "tell", "which", "and", "or", "to"
        }

        query_words = {
            word.lower().strip(".,!?")
            for word in query.split()
        } - stop_words

        memories = self.get_memories()

        scored_memories = []

        for memory in memories:

            memory_id, information, category = memory

            memory_words = {
                word.lower().strip(".,!?")
                for word in information.split()
            }

            score = len(query_words & memory_words)

            if score > 0:
                scored_memories.append(
                    (score, memory)
                )

        scored_memories.sort(
            key=lambda item: item[0],
            reverse=True
        )

        return [
            item[1]
            for item in scored_memories[:limit]
        ]
