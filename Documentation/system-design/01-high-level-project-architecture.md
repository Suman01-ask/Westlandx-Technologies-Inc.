                           INTERNET
                               │
                               │
                    https://westlandx.com
                               │
                               ▼
                     ┌──────────────────┐
                     │  Web Browser      │
                     │ Chrome / Edge     │
                     │ Safari / Firefox  │
                     └─────────┬─────────┘
                               │
                         HTTPS Request
                               │
                               ▼
                    ┌──────────────────┐
                    │      Nginx        │
                    │ Reverse Proxy     │
                    │ Port 80 / 443     │
                    └─────────┬─────────┘
                               │
                     Proxy Request
                               │
                               ▼
                    ┌──────────────────┐
                    │ Flask Application│
                    │ Business Logic   │
                    │ Port 5000        │
                    └─────────┬─────────┘
                               │
                       SQL Queries
                               │
                               ▼
                    ┌──────────────────┐
                    │ SQLite Database  │
                    │ Employee Data    │
                    │ Leave Records    │
                    │ Assets           │
                    └──────────────────┘