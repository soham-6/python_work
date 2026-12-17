from name_function import get_formatted_name

def test_first_last_name():
    """Do names like 'Alice Jones' work?"""
    formatted_name = get_formatted_name("alice", "jones")
    assert formatted_name == "Alice Jones"

def test_first_middle_last_name():
    """Do names like 'Alice Jones' work?"""
    formatted_name = get_formatted_name("alice", "jones", "adam")
    assert formatted_name == "Alice Adam Jones"