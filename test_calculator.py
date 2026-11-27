from grade import calculate_grade

def test_grade():
    assert calculate_grade(95) == "A"

def test_fail():
    assert calculate_grade(35) == "Fail"