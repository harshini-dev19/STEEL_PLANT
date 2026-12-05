from flask import Blueprint

attendance = Blueprint('attendance', __name__)

@attendance.route('/attendance')
def attendance_page():
    return "Attendance Page Working"