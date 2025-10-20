def password_checker(password):
    try:
        if not isinstance(password, str):
            raise TypeError("Password harus berupa string!")
        
        # Kriteria password
        length = len(password) >= 8
        has_upper = any(c.isupper() for c in password)
        has_lower = any(c.islower() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(not c.isalnum() for c in password)
        
        # Logika penilaian
        score = sum([length, has_upper, has_lower, has_digit, has_symbol])
        
        if score <= 2:
            return "Weak"
        elif score == 3 or score == 4:
            return "Medium"
        else:
            return "Strong"
    
    except Exception as e: