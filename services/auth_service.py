from werkzeug.security import check_password_hash, generate_password_hash

ROLE_DASHBOARDS = {
    "admin": "dashboard/admin.html",
    "employee": "dashboard/employee.html",
    "worker": "dashboard/worker.html",
    "trainer": "dashboard/trainer.html",
}

# Starter demo accounts for local testing — replace with database/hashed credentials later
DEMO_USERS = {
    "admin@steelplant.local": {
        "password_hash": generate_password_hash("Admin@123"),
        "role": "admin",
        "name": "Plant Admin",
    },
    "employee@steelplant.local": {
        "password_hash": generate_password_hash("Employee@123"),
        "role": "employee",
        "name": "Plant Employee",
    },
    "worker@steelplant.local": {
        "password_hash": generate_password_hash("Worker@123"),
        "role": "worker",
        "name": "Plant Worker",
    },
    "trainer@steelplant.local": {
        "password_hash": generate_password_hash("Trainer@123"),
        "role": "trainer",
        "name": "Safety Trainer",
    },
}


def authenticate_user(email: str, password: str, role: str):
    normalized_email = (email or "").strip().lower()
    selected_role = (role or "").strip().lower()

    if not normalized_email or not password or selected_role not in ROLE_DASHBOARDS:
        return None, "Please enter a valid email, password, and role."

    user = DEMO_USERS.get(normalized_email)
    if not user or not check_password_hash(user["password_hash"], password):
        return None, "Invalid email or password."

    if user["role"] != selected_role:
        return None, f"This account is not registered under the '{selected_role}' role."

    return {"email": normalized_email, "role": selected_role, "name": user["name"]}, None


def get_dashboard_template(role: str) -> str:
    return ROLE_DASHBOARDS.get((role or "").strip().lower(), "dashboard/dashboard.html")