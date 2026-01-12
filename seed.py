from app import app
from extensions import db
from models import Role, User





with app.app_context():
        db.create_all()

        roles = {
            "Admin": "Manages the hospital.",
            "Doctor": "Doctor registered in the hospital",
            "Patient": "Those who came for treatment in hospital"
        }

        for role_name, desc in roles.items():
            if not Role.query.filter_by(role_name=role_name).first():
                db.session.add(Role(role_name=role_name, description=desc))
                print(f"Added role: {role_name}")
        db.session.commit()

        admin_role = Role.query.filter_by(role_name="Admin").first()

        admin = User.query.filter_by(email="admin@hospital.com").first()

        if not admin:
            admin = User(
                email="admin@hospital.com",
                password="admin123",
                name="Admin",
                age=35,
                gender="Female",
                role=admin_role
            )
            db.session.add(admin)
            db.session.commit()
            print("Created admin user.")
        else:
            if not admin.role_id:
                admin.role_id = admin_role.rid
                db.session.commit()
                print("Fixed missing admin role link.")