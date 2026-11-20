import sys
import os

# Add the backend directory to the path so imports work
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.database import SessionLocal, engine, Base
from app.models import User
from app.security import get_password_hash

def create_admin():
    print("--- Loco Admin Setup ---")
    email = input("Enter admin email: ").strip()
    password = input("Enter admin password (will be hashed): ").strip()
    name = input("Enter admin name (default: System Admin): ").strip() or "System Admin"

    # Ensure database tables exist
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Check if user already exists
        existing_user = db.query(User).filter(User.email == email).first()
        
        if existing_user:
            print(f"\n⚠️ User '{email}' already exists. Updating role to 'admin' and resetting password...")
            existing_user.hashed_password = get_password_hash(password) # Backend hashes it here
            existing_user.role = "admin"
        else:
            print(f"\n✨ Creating new admin user '{email}'...")
            new_admin = User(
                name=name,
                email=email,
                hashed_password=get_password_hash(password), # Backend hashes it here
                role="admin",
                city_town="HQ",
                country="Global",
                is_active=True
            )
            db.add(new_admin)
        
        db.commit()
        print("✅ Success! Admin user created/updated securely.")
        
    except Exception as e:
        db.rollback()
        print(f"❌ Error: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    create_admin()