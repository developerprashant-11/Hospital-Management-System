from extensions import db
from datetime import time


class User(db.Model):
    __tablename__ = "User"
    uid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(110), unique=True, nullable=False)
    password = db.Column(db.String(130), nullable=False)
    name = db.Column(db.String(80), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    is_blacklisted = db.Column(db.Boolean, nullable=False, default=False)
    specialization = db.Column(db.String, nullable=True)
    fees = db.Column(db.Integer, nullable=True)
    role_id = db.Column(db.Integer, db.ForeignKey('Role.rid'), nullable=False)
    role = db.relationship('Role', backref='users')


class Role(db.Model):
    __tablename__ = "Role"
    rid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    role_name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(200))


class Appointment(db.Model):
    __tablename__ = "Appointment"
    aid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('User.uid'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('User.uid'), nullable=False)
    slot_id = db.Column(db.Integer, db.ForeignKey('AvailableSlot.sid'), nullable=False, unique=True)
    status = db.Column(db.String(20), nullable=False, default="booked")
    diagnosis = db.Column(db.Text, nullable=True)
    prescription = db.Column(db.Text, nullable=True)
    notes = db.Column(db.Text, nullable=True)
    reason = db.Column(db.String(250), nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())
    patient = db.relationship('User', foreign_keys=[patient_id], backref='appointments_as_patient')
    doctor = db.relationship('User', foreign_keys=[doctor_id], backref='appointment_as_doctor')
    slot = db.relationship('AvailableSlot', backref='appointment')

    def __repr__(self):
        return f"<Appointment doctor = {self.doctor_id} patient = {self.patient_id}, slot = {self.slot_id} status = {self.status}>"


class AvailableSlot(db.Model):
    __tablename__ = 'AvailableSlot'
    sid = db.Column(db.Integer, primary_key=True, autoincrement=True)
    doctor_id = db.Column(db.Integer, db.ForeignKey('User.uid'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)
    is_booked = db.Column(db.Boolean, nullable=False, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())
    duration = db.Column(db.Integer, nullable=False, server_default="15")
    doctor = db.relationship('User', backref='available_slots')
    __table_args__ = (db.UniqueConstraint('doctor_id', 'date', 'time', name='uix_doctor_slot'),)

    def __repr__(self):
        return f"<Slot {self.date} {self.time} doctor={self.doctor_id} booked={self.is_booked}>"
