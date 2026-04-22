import sqlite3

# 1. Hardcoded Secret (Catches the API Key rule)
STRIPE_SECRET_KEY = "sk_live_51Mabcde1234567890"

def process_refund(user_id, refund_amount):
    db = sqlite3.connect('production.db')
    
    # 2. SQL Injection Vulnerability (Catches the DB rule)
    query = f"UPDATE users SET balance = balance + {refund_amount} WHERE id = {user_id}"
    db.execute(query)
    db.commit()

def calculate_dynamic_tax(tax_formula_string):
    # 3. Dangerous Function (Catches the eval/exec rule)
    return eval(tax_formula_string)

