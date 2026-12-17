import pytest
from employee import Employee

# def test_give_default_raise():
#     """Raise the annual_salary by default."""
#     employee_1 = Employee("Andy", "Jones", 20000)
#     employee_1.give_raise()
#     assert employee_1.annual_salary == 25000

# def test_give_custom_raise():
#     """Raise the annual_salary by custom."""
#     employee_1 = Employee("Andy", "Jones", 20000)
#     employee_1.give_raise(10000)
#     assert employee_1.annual_salary == 30000

@pytest.fixture
def employee():
    """Create an instance on employee"""
    employee = Employee("Alice", "Jones", 30000)
    return employee

def test_give_default_raise(employee):
    """Raise the annual_salary by default."""
    employee.give_raise()
    assert employee.annual_salary == 35000

def test_give_custom_raise(employee):
    """Raise the annual_salary by custom."""
    employee.give_raise(10000)
    assert employee.annual_salary == 40000