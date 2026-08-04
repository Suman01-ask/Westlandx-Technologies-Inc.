# hey do you understand the requirements of the project? 

import os
import logging
from flask import Flask


def user_dashboard():
    """Return the default dashboard payload for a regular employee."""
    return {
        "dashboard": "user",
        "allowed_sections": ["profile", "leave", "attendance"],
    }


def admin_dashboard():
    """Return the default dashboard payload for an admin employee."""
    return {
        "dashboard": "admin",
        "allowed_sections": ["profile", "leave", "attendance", "employee_management"],
    }

def create_app():
    app = Flask(__name__)

    # Load configuration values
    app.config['username'] = os.getenv('USERNAME', 'default_username')
    app.config['password'] = os.getenv('PASSWORD', 'default_password')

    logging.info('configuration values initialized.')
    return app


def determine_employee_access(employee):
    """Return the dashboard payload for a single employee."""
    role = getattr(employee, 'role', None)
    if role is None and isinstance(employee, dict):
        role = employee.get('role', 'user')
    if role is None:
        role = 'user'

    return admin_dashboard() if role.lower() == 'admin' else user_dashboard()


def finding_employe_roles(employees):
    """Return a role lookup map for employee entries."""
    role_map = {}
    for employee in employees:
        name = getattr(employee, 'name', None)
        role = getattr(employee, 'role', None)
        if isinstance(employee, dict):
            name = employee.get('name', 'unknown')
            role = employee.get('role', 'user')

        role_map[name] = role or 'user'
    return role_map


def access_control(employees):
    """Provide a simple role-based access control summary."""
    access_data = []
    for employee in employees:
        name = getattr(employee, 'name', None)
        role = getattr(employee, 'role', None)
        if isinstance(employee, dict):
            name = employee.get('name', 'unknown')
            role = employee.get('role', 'user')

        access_data.append({
            'employee': name,
            'role': role or 'user',
            'dashboard': determine_employee_access(employee),
        })
    return access_data


def main():
    app = create_app()

    employees = [
        {'name': 'Alice', 'role': 'admin'},
        {'name': 'Bob', 'role': 'user'},
    ]

    role_map = finding_employe_roles(employees)
    access_data = access_control(employees)

    logging.info('employee roles found: %s', role_map)
    logging.info('access control summary: %s', access_data)
    return app




