from dotenv import load_dotenv
import os

load_dotenv()

test = os.getenv("APP_NAME")
host = os.getenv("DB_HOST")
port = os.getenv("DB_PORT")
password = os.getenv("DB_PASSWORD")
db_name = os.getenv("DB_NAME")

print(f"host: {host}, port: {port}, password: {password}, db_name: {db_name}")