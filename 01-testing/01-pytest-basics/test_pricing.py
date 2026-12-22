from pricing import calculate_pric

def test_low_occupancy():
    assert calculate_pric(500, 30) == 500
    
