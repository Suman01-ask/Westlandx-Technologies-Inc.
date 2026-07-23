Westlandx-Internal-Operations-Portal/
│
├── application/
│   │
│   ├── app.py                     # Flask application entry point
│   ├── config.py                  # Application configuration
│   ├── requirements.txt           # Python dependencies
│   ├── .env                       # Environment variables (not committed)
│   ├── .gitignore
│   │
│   ├── static/
│   │   ├── css/
│   │   ├── js/
│   │   ├── images/
│   │   └── uploads/
│   │
│   ├── templates/
│   │   ├── base.html
│   │   ├── login.html
│   │   ├── dashboard.html
│   │   ├── employees/
│   │   ├── leave/
│   │   ├── assets/
│   │   └── announcements/
│   │
│   ├── routes/
│   │   ├── auth.py
│   │   ├── dashboard.py
│   │   ├── employee.py
│   │   ├── leave.py
│   │   ├── asset.py
│   │   └── announcement.py
│   │
│   ├── models/
│   │   ├── employee.py
│   │   ├── leave.py
│   │   ├── asset.py
│   │   └── announcement.py
│   │
│   ├── services/
│   │   ├── auth_service.py
│   │   ├── employee_service.py
│   │   ├── leave_service.py
│   │   └── asset_service.py
│   │
│   ├── database/
│   │   ├── app.db
│   │   └── migrations/
│   │
│   └── utils/
│       ├── validators.py
│       ├── helpers.py
│       └── constants.py
│
├── documentation/
│   ├── brd/
│   ├── frs/
│   ├── system-design/
│   │   ├── 01-high-level-project-architecture.md
│   │   ├── 02-folder-structure.md
│   │   ├── 03-database-schema.md
│   │   ├── 04-user-roles.md
│   │   ├── 05-application-workflow.md
│   │   ├── 06-wireframes.md
│   │   ├── 07-api-endpoints.md
│   │   └── 08-route-mapping.md
│   │
│   └── images/
│
├── scripts/
│   ├── setup.sh
│   └── deploy.sh
│
├── tests/
│   ├── test_auth.py
│   ├── test_employee.py
│   └── test_leave.py
│
├── README.md
├── LICENSE
└── CHANGELOG.md