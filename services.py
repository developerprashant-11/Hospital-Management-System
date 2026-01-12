from datetime import datetime, date, timedelta
from sqlalchemy import and_, or_
from extensions import db
from models import Appointment, AvailableSlot
from config import Config

PREDEFINED_SLOTS = Config.PREDEFINED_SLOTS



COMPLETION_WINDOW_MINUTES = 30


def appointment_window(slot):
    start = datetime.combine(slot.date, slot.time)
    end = start + timedelta(minutes = COMPLETION_WINDOW_MINUTES)
    return start, end


def mark_missed_if_expired(appt):
    if appt.status != "booked":
        return False
    
    now = datetime.now()
    _, end = appointment_window(appt.slot)

    if now > end:
        appt.status = "missed"
        appt.slot.is_booked = False
        db.session.commit()
        return True
    
    return False

    



def ensure_future_slots(doctor_id, days_ahead=7):
    today = date.today()
    created = 0

    for i in range(days_ahead):
        slot_date = today + timedelta(days=i)
        for slot_time in PREDEFINED_SLOTS:
            existing = AvailableSlot.query.filter_by(
                doctor_id=doctor_id,
                date=slot_date,
                time=slot_time
            ).first()
            if not existing:
                db.session.add(AvailableSlot(
                    doctor_id=doctor_id,
                    date=slot_date,
                    time=slot_time,
                    is_booked=False
                ))
                created += 1

    if created:
        db.session.commit()
    return created


def cleanup_old_slots(doctor_id=None):
    now = datetime.now()
    today = now.date()
    current_time = now.time()

    q = AvailableSlot.query
    if doctor_id is not None:
        q = q.filter(AvailableSlot.doctor_id == doctor_id)

    q = q.filter(
        or_(
            AvailableSlot.date < today,
            and_(AvailableSlot.date == today, AvailableSlot.time < current_time)
        ),
        AvailableSlot.is_booked == False
    )

    deleted = 0
    for slot in q.all():
        if not getattr(slot, 'appointment', None):
            db.session.delete(slot)
            deleted += 1

    if deleted:
        db.session.commit()
    return deleted
