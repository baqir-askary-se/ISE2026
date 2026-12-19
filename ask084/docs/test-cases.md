# YunRide test cases

| ID | Linked to | Steps | Expected | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC-01 | FR-01 | Register a new passenger with valid data | Account created, redirected to login | Registered passenger `19900000099` with 8+ char password; account created and redirected to `/login`. | PASS |
| TC-02 | FR-01 | Register with a 10-digit phone | Error "exactly 11 digits" | Submitted 10-digit phone; validation error displayed stating phone must be exactly 11 digits. | PASS |
| TC-03 | FR-01 | Register again with an existing phone | Error "already registered" | Submitted existing seed phone `19900000001`; error shown that the phone number is already registered. | PASS |
| TC-04 | FR-01 | Register with a 7-character password | Error about password length | Submitted 7-character password; validation error shown requiring at least 8 characters. | PASS |
| TC-05 | FR-01 | Register as driver, leave plate empty | Error about vehicle plate | Selected Driver role and left plate empty; validation error shown for vehicle plate. | PASS |
| TC-06 | FR-02 | Log in as passenger, driver, admin | Each sees its own home page | Admin `19900000000` opened `/admin/` (1 ADMIN, 2 PASSENGER, 5 DRIVER); Passenger `19900000001` opened `/passenger/` (Welcome, Passenger Li Na); Driver `19900000011` opened `/driver/` (BYD Qin, APPROVED, OFFLINE). | PASS |
| TC-07 | FR-02 | Log in with a wrong password | "Invalid phone number or password." | Submitted correct phone with wrong password; login page displayed "Invalid phone number or password." | PASS |
| TC-08 | FR-02 | Enter 5 wrong passwords | Locked 10 min; correct password also refused | Entered 5 wrong passwords; account locked for 10 minutes and correct password was also refused during lockout. Verified `failed_attempts` and `locked_until` in MySQL. | PASS |
| TC-09 | FR-03 | Log in as passenger, open /admin/ | 403 page | Logged in as Passenger `19900000001` and visited `/admin/`; received 403 Forbidden / access denied page. | PASS |
| TC-10 | FR-03 | Open /passenger/ without logging in | Redirected to login | Opened `/passenger/` in an incognito window; automatically redirected to `/login`. | PASS |
| TC-11 | NFR-05 | Type `' OR '1'='1` as the phone | Login fails, no crash | Entered `' OR '1'='1` as phone with any password; login failed with invalid credentials message, no server crash (parameterized queries used). | PASS |
| TC-12 | NFR-04 | Check password_hash in MySQL | Hash only, no plain text | Queried `SELECT phone, password_hash FROM yunride.users;` in MySQL Workbench; all `password_hash` values are salted hashes, no plain-text passwords stored. | PASS |
| TC-13 | NFR-06 | Set session lifetime to 1 min temporarily, wait, refresh | Redirected to login | Temporarily reduced session lifetime to 1 minute, waited over 1 minute and refreshed `/passenger/`; redirected to `/login`. | PASS |
| TC-14 | FR-19 (early) | Suspend passenger in MySQL, refresh a passenger page | Logged out with a message | Updated passenger `19900000002` to `account_status='SUSPENDED'` in MySQL and refreshed `/passenger/`; session was logged out and suspension message shown. | PASS |