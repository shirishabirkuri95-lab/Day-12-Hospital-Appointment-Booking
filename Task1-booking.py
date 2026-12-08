# booking.py - Hospital Appointment Booking Logic
from datetime import datetime, date

bookings = []

def book_appointment(doctor_id, patient_name, appt_date, time_slot):
    if not doctor_id or not isinstance(doctor_id, int):
        return {"error": "Invalid doctor ID"}, 400
    if not patient_name or len(patient_name.strip()) == 0:
        return {"error": "Patient name is required"}, 400
    try:
        d = datetime.strptime(appt_date, "%Y-%m-%d").date()
    except:
        return {"error": "Invalid date format, use YYYY-MM-DD"}, 400
    if d < date.today():
        return {"error": "Cannot book past date"}, 400
    if not time_slot or ":" not in time_slot:
        return {"error": "Invalid time format"}, 400
    for b in bookings:
        if b["doctor_id"] == doctor_id and b["date"] == appt_date and b["time"] == time_slot:
            return {"error": "Slot already booked"}, 409
    new_booking = {"doctor_id": doctor_id, "patient": patient_name, "date": appt_date, "time": time_slot, "status": "Confirmed"}
    bookings.append(new_booking)
    return new_booking, 201

def get_bookings():
    return bookings
