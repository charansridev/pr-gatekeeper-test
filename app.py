# App configuration
API_KEY = "sk-1234567890abcdef"
DB_PASSWORD = "admin123"

def get_user(user_input):
    query = f"SELECT * FROM users WHERE name = {user_input}"
    return db.execute(query)

def calculate_tax(amount):
    return amount * 0.18
