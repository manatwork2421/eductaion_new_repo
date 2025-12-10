from grading import is_pass
def test_is_pass_for_passing_score():
    assert is_pass(70) is True

def test_is_pass_for_failing_score():
    assert is_pass(30) is False  

    