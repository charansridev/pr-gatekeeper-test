API_KEY = "sk-1234567890abcdef"
def get_user(user_input):
    query = f"SELECT * FROM users WHERE name = {user_input}"
    return db.execute(query)
  
