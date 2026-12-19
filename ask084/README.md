# YunRide - Ride-Hailing Prototype (Kunming)

Final project for Introduction to Software Engineering (Yunnan University, 2026).
Stack: Python, Flask, MySQL. GPS and payment are simulated.

## Setup
1. Install Python 3.10+ and MySQL 8.
2. In MySQL create the database and user:
   ```sql
   CREATE DATABASE yunride CHARACTER SET utf8mb4;
   CREATE USER 'yunride_user'@'localhost' IDENTIFIED BY 'your_password';
   GRANT ALL ON yunride.* TO 'yunride_user'@'localhost';
   ```
3. Create the tables: run `sql/schema.sql`, then `sql/seed.sql`.
4. Create a virtual environment and install packages:
   ```
   python -m venv venv
   venv\Scripts\activate          (Windows)   |   source venv/bin/activate  (macOS/Linux)
   pip install -r requirements.txt
   ```
5. Copy `.env.example` to `.env` and fill in your values.
6. Create demo users: `python seed_users.py`
7. Run tests: `python -m pytest tests -v`
8. Start the app: `python run.py` then open http://127.0.0.1:5000

## Demo accounts
| Role | Phone | Password |
|---|---|---|
| Admin | 19900000000 | Admin@2026 |
| Passenger | 19900000001 | Pass@2026 |
| Driver (approved) | 19900000011 | Drive@2026 |

## Progress
- [x] Step 1: database schema and seed data
- [x] Step 2: config, login, registration, roles
- [ ] Step 3 onward: fare, ride request, matching, trips, payment, admin
