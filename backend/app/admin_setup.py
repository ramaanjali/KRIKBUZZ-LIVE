import os

from sqlalchemy.orm import Session

from app.database import SessionLocal

from app.models import User

from app.security import hash_password


def create_admin():

    db: Session = SessionLocal()

    try:

        admin_email = os.getenv(
            "ADMIN_EMAIL",
            ""
        ).strip().lower()

        admin_password = os.getenv(
            "ADMIN_PASSWORD",
            ""
        )

        if not admin_email or not admin_password:

            print("Admin credentials not configured")

            return

        if len(admin_password) < 12:

            raise ValueError(
                "Admin password must have at least 12 characters"
            )

        admin = db.query(User).filter(
            User.email == admin_email
        ).first()

        if admin:

            if admin.role != "admin":

                admin.role = "admin"

                db.commit()

                print("Existing account promoted to admin")

            return

        new_admin = User(

            name="Krikbuzz Administrator",

            email=admin_email,

            hashed_password=hash_password(
                admin_password
            ),

            role="admin",

            is_active=True

        )

        db.add(new_admin)

        db.commit()

        print("Admin account created successfully")

    finally:

        db.close()