def calculate_pric(base_price, occupancy):
    if occupancy > 80:
        return base_price * 1.20
    elif occupancy > 50:
        return base_price * 1.10    
    else:
        return base_price