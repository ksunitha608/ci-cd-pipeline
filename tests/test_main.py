from src.main import add_function

def test_add_function():
    assert add_function(5,3) == 8
    assert add_function(0,0) == 0

    