from datetime import datetime
from . import db

class Patient(db.Model):
    __tablename__ = 'patients'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    address = db.Column(db.String(200))
    contact_number = db.Column(db.String(15))
    email = db.Column(db.String(100))
    medical_history = db.Column(db.Text)
    allergies = db.Column(db.Text)
    medications = db.Column(db.Text)
    preferences = db.Column(db.Text)
    family_contacts = db.Column(db.JSON)

class Caregiver(db.Model):
    __tablename__ = 'caregivers'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer)
    contact_number = db.Column(db.String(15))
    email = db.Column(db.String(100))
    qualifications = db.Column(db.Text)
    certifications = db.Column(db.JSON)
    work_history = db.Column(db.JSON)
    evaluations = db.Column(db.JSON)
    availability = db.Column(db.JSON)
    last_login = db.Column(db.DateTime, default=datetime.utcnow)

class Shift(db.Model):
    __tablename__ = 'shifts'
    id = db.Column(db.Integer, primary_key=True)
    caregiver_id = db.Column(db.Integer, db.ForeignKey('caregivers.id'))
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'))
    date = db.Column(db.Date)
    start_time = db.Column(db.Time)
    end_time = db.Column(db.Time)
    notes = db.Column(db.Text)
    next_shift_caregiver = db.Column(db.Integer, db.ForeignKey('caregivers.id'))

class Feedback(db.Model):
    __tablename__ = 'feedbacks'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'))
    caregiver_id = db.Column(db.Integer, db.ForeignKey('caregivers.id'))
    date = db.Column(db.Date)
    satisfaction_level = db.Column(db.Integer)  # Ex: 1 a 5
    comments = db.Column(db.Text)
    complaint = db.Column(db.Text)
