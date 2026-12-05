from models.attendance_model import Attendance, db
from datetime import datetime, date

# CHECK IN
def check_in(emp_id):
    today = date.today()

    record = Attendance.query.filter_by(emp_id=emp_id, date=today).first()

    if not record:
        new_entry = Attendance(
            emp_id=emp_id,
            check_in=datetime.now()
        )
        db.session.add(new_entry)
        db.session.commit()
        return "Checked In"
    
    return "Already Checked In"


# CHECK OUT
def check_out(emp_id):
    today = date.today()

    record = Attendance.query.filter_by(emp_id=emp_id, date=today).first()

    if record and not record.check_out:
        record.check_out = datetime.now()
        db.session.commit()
        return "Checked Out"

    return "Already Checked Out or Not Checked In"


# GET TODAY STATUS
def get_today_status(emp_id):
    today = date.today()

    record = Attendance.query.filter_by(emp_id=emp_id, date=today).first()

    return record