
import database

database.init_db()

database.save_message(
    "session_1",
    "user",
    "Hello chatbot!"
)

print("Database successfully created!")
print(database.get_messages())
