from grades import calculate_average

def test_calculate_average():
    avg = calculate_average("grades.csv")

    expected = 999999
    assert avg == expected, f"Нету {expected}"