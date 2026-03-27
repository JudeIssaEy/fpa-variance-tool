from src.variance_calculator import calculate_variance

def test_calculate_variance():
    assert calculate_variance(120, 100) == 20
    assert calculate_variance(80, 100) == -20