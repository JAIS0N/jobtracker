"""Create a disposable JobTracker demo account with screenshot-ready applications.

Run from the backend directory with the virtual environment active:
    py seed_demo.py

Running this script again replaces applications belonging only to this demo user.
It does not change any other account's data.
"""

from datetime import datetime, timedelta, timezone

from app.auth import hash_password, normalize_email
from app.database import Base, SessionLocal, engine
from app.models import Application, User


DEMO_EMAIL = "demo@jobtracker.local"
DEMO_PASSWORD = "JobTrackerDemo!2026"

DEMO_APPLICATIONS = [
    {
        "company": "Northstar AI",
        "role": "Software Engineer, New Grad",
        "location": "San Francisco, CA",
        "source": "linkedin",
        "status": "wishlist",
        "days_ago": 0,
    },
    {
        "company": "Maple Systems",
        "role": "Backend Engineer",
        "location": "Seattle, WA (Remote)",
        "source": "linkedin",
        "status": "applied",
        "days_ago": 1,
    },
    {
        "company": "Brightside Labs",
        "role": "Full Stack Developer",
        "location": "Austin, TX",
        "source": "indeed",
        "status": "applied",
        "days_ago": 2,
    },
    {
        "company": "Cedar Robotics",
        "role": "Machine Learning Engineer",
        "location": "Boston, MA (Hybrid)",
        "source": "greenhouse",
        "status": "oa",
        "days_ago": 3,
    },
    {
        "company": "Cloud Harbor",
        "role": "Platform Engineer",
        "location": "New York, NY",
        "source": "linkedin",
        "status": "interview",
        "days_ago": 4,
    },
    {
        "company": "Juniper Works",
        "role": "Product Engineer",
        "location": "Portland, OR (Remote)",
        "source": "lever",
        "status": "offer",
        "days_ago": 5,
    },
    {
        "company": "Summit Analytics",
        "role": "Data Engineer",
        "location": "Denver, CO",
        "source": "indeed",
        "status": "rejected",
        "days_ago": 6,
    },
    {
        "company": "Willow Finance",
        "role": "Frontend Engineer",
        "location": "Chicago, IL (Hybrid)",
        "source": "greenhouse",
        "status": "applied",
        "days_ago": 7,
    },
]


def seed_demo_data() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        email = normalize_email(DEMO_EMAIL)
        user = db.query(User).filter(User.email == email).first()
        if user is None:
            user = User(email=email, name="JobTracker Demo")
            db.add(user)
            db.flush()

        # Keep the documented demo credentials usable after every seed run.
        user.name = "JobTracker Demo"
        user.password_hash = hash_password(DEMO_PASSWORD)

        # Only replace records owned by this dedicated demo account.
        db.query(Application).filter(Application.user_id == user.id).delete()
        now = datetime.now(timezone.utc)
        for item in DEMO_APPLICATIONS:
            days_ago = item["days_ago"]
            created_at = now - timedelta(days=days_ago)
            db.add(
                Application(
                    user_id=user.id,
                    company=item["company"],
                    role=item["role"],
                    location=item["location"],
                    job_url=f"https://example.com/jobs/{item['company'].lower().replace(' ', '-')}",
                    source=item["source"],
                    status=item["status"],
                    notes="Sample data for JobTracker screenshots.",
                    tags="demo",
                    salary_min=90000,
                    salary_max=150000,
                    salary_text="$90k–$150k",
                    job_description="Fictional sample role for local screenshots.",
                    created_at=created_at,
                    updated_at=created_at,
                )
            )

        db.commit()
        print(f"Seeded {len(DEMO_APPLICATIONS)} sample jobs for {DEMO_EMAIL}.")
        print(f"Demo password: {DEMO_PASSWORD}")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed_demo_data()
