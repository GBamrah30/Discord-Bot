from dotenv import load_dotenv
import os

# Information to log in
load_dotenv()
login = os.getenv("token")
user = os.getenv("user_id")
guild = os.getenv("guild")
database = os.getenv("database_path")
