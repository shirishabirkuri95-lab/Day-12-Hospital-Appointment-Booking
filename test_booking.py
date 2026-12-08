import pytest
from booking import book_appointment, bookings

@pytest.fixture(autouse=True)
def clear():
    bookings.clear()

def test_valid_booking():
    res, code = book_appointment(1, "Shirisha", "2030-01-15", "10:00")
    assert code == 201
    assert res["status"] == "Confirmed"

def test_invalid_doctor_id():
    res, code = book_appointment(None, "Shirisha", "2030-01-15", "10:00")
    assert code == 400

def test_missing_patient_name():
    res, code = book_appointment(1, "", "2030-01-15", "10:00")
    assert code == 400

def test_past_date_booking():
    res, code = book_appointment(1, "Shirisha", "2020-01-01", "10:00")
    assert code == 400

def test_duplicate_slot_booking():
    book_appointment(1, "Shirisha", "2030-01-15", "10:00")
    res, code = book_appointment(1, "Ravi", "2030-01-15", "10:00")
    assert code == 409

def test_invalid_time_format():
    res, code = book_appointment(1, "Shirisha", "2030-01-15", "1000")
    assert code == 400

@pytest.mark.parametrize("doctor_id,patient,date,time_slot,expected", [
    (2, "Anu", "2030-02-10", "11:00", 201),
    (0, "Anu", "2030-02-10", "11:00", 400),
])
def test_parametrized(doctor_id, patient, date, time_slot, expected):
    res, code = book_appointment(doctor_id, patient, date, time_slot)
    assert code == expected
