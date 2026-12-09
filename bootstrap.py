
from getpass import getpass

from flask_bcrypt import generate_password_hash

from app import app
from db import db

from models.role import Roles
from models.organization import Organizations
from models.app_user import AppUsers


def bootstrap_super_admin():
    with app.app_context():
        try:
            print("\n--- Initial Super Admin Setup ---\n")

            organization_name = input("Organization name: ").strip()
            organization_email = input("Organization email: ").strip()

            first_name = input("Admin first name: ").strip()
            last_name = input("Admin last name: ").strip()
            admin_email = input("Admin email: ").strip()

            password = getpass("Admin password: ")
            confirm_password = getpass("Confirm password: ")

            if not all([
                organization_name,
                organization_email,
                first_name,
                last_name,
                admin_email,
                password
            ]):
                print("Error: All fields are required.")
                return

            if password != confirm_password:
                print("Error: Passwords do not match.")
                return

            existing_user = db.session.query(AppUsers).filter_by(
                email=admin_email
            ).first()

            if existing_user:
                print("Error: A user with this email already exists.")
                return

            role = db.session.query(Roles).filter_by(
                role_name="super-admin"
            ).first()

            if not role:
                role = Roles(role_name="super-admin")
                db.session.add(role)
                db.session.flush()

            organization = db.session.query(Organizations).filter_by(
                organization_name=organization_name
            ).first()

            if not organization:
                existing_org_email = db.session.query(Organizations).filter_by(
                    email=organization_email
                ).first()

                if existing_org_email:
                    print("Error: Organization email already exists.")
                    return

                organization = Organizations(
                    organization_name=organization_name,
                    email=organization_email
                )

                db.session.add(organization)
                db.session.flush()

            hashed_password = generate_password_hash(
                password
            ).decode("utf-8")

            admin = AppUsers(
                organization_id=organization.organization_id,
                role_id=role.role_id,
                first_name=first_name,
                last_name=last_name,
                email=admin_email,
                password=hashed_password,
                active=True
            )

            db.session.add(admin)
            db.session.commit()

            print("\nSuper-admin created successfully!")
            print(f"Organization: {organization.organization_name}")
            print(f"Admin email: {admin.email}")
            print(f"Role: {role.role_name}")

        except Exception as error:
            db.session.rollback()
            print(f"\nBootstrap failed: {error}")


if __name__ == "__main__":
    bootstrap_super_admin()
