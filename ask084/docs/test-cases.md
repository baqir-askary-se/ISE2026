# YunRide test cases

Fill "Actual result" and "Pass/Fail" yourself after running each test.

| ID | Linked to | Steps | Expected | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC-01 | FR-01 | Register a new passenger with valid data | Account created, redirected to login | | |
| TC-02 | FR-01 | Register with a 10-digit phone | Error "exactly 11 digits" | | |
| TC-03 | FR-01 | Register again with an existing phone | Error "already registered" | | |
| TC-04 | FR-01 | Register with a 7-character password | Error about password length | | |
| TC-05 | FR-01 | Register as driver, leave plate empty | Error about vehicle plate | | |
| TC-06 | FR-02 | Log in as passenger, driver, admin | Each sees its own home page | | |
| TC-07 | FR-02 | Log in with a wrong password | "Invalid phone number or password." | | |
| TC-08 | FR-02 | Enter 5 wrong passwords | Locked 10 min; correct password also refused | | |
| TC-09 | FR-03 | Log in as passenger, open /admin/ | 403 page | | |
| TC-10 | FR-03 | Open /passenger/ without logging in | Redirected to login | | |
| TC-11 | NFR-05 | Type `' OR '1'='1` as the phone | Login fails, no crash | | |
| TC-12 | NFR-04 | Check password_hash in MySQL | Hash only, no plain text | | |
| TC-13 | NFR-06 | Set session lifetime to 1 min temporarily, wait, refresh | Redirected to login | | |
| TC-14 | FR-19 (early) | Suspend passenger in MySQL, refresh a passenger page | Logged out with a message | | |

Unlock an account while testing:
`UPDATE users SET locked_until=NULL, failed_attempts=0 WHERE phone='19900000001';`

## Code step 3: fare estimate

| ID | Linked to | Steps | Expected | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC-15 | FR-05, BR-01 | Run `python -m pytest tests/test_fare.py -v` | 7 passed | | |
| TC-16 | FR-05 | Passenger: pick South Station and Changshui Airport, press Get fare | Fare shown with the formula `8.00 + km x 2.30` | | |
| TC-17 | FR-04, UC-01 A1 | Choose the same place for pickup and destination | Error "Choose different places" | | |
| TC-18 | NFR-01 | Look at "Calculated in X ms" on the result | X is below 2000 (record the value, repeat 5 times) | | |
| TC-19 | FR-22 (early) | In MySQL: `INSERT INTO fare_settings (base_fee, rate_per_km) VALUES (8.00, 2.50);` then get a fare again | New rate used; delete that extra row afterwards | | |
| TC-20 | FR-03 | Log in as driver, open `/passenger/estimate` | 403 page | | |
| TC-21 | UC-01 E1 | `python -m pytest tests/test_map_service.py -v` | 6 passed | | |

## Code steps 4 to 11 (manual, run in the browser; automated twins are in tests/test_flow.py)

| ID | Linked to | Steps | Expected | Actual result | Pass/Fail |
|---|---|---|---|---|---|
| TC-22 | FR-06, BR-02 | Driver online at South Station; passenger books South Station to Airport | Ride REQUESTED, driver sees request | | |
| TC-23 | FR-06 | Two drivers online, one 0 km and one 2 km away | Nearest driver is offered first; the other sees nothing | | |
| TC-24 | BR-02 | Only a driver 24 km away is online | Ride CANCELLED, NO_DRIVER_AVAILABLE | | |
| TC-25 | FR-24, BR-09 | Passenger presses Confirm twice / books while a ride is active | Only one ride exists | | |
| TC-26 | FR-14 | Driver presses Accept | Ride DRIVER_ARRIVING, driver ON_TRIP | | |
| TC-27 | BR-03 | Driver presses Reject | Next nearest driver gets the request | | |
| TC-28 | BR-04, FR-15 | Three drivers reject in turn | Ride CANCELLED, NO_DRIVER_AVAILABLE; 4th driver never asked | | |
| TC-29 | FR-15, BR-03 | Driver does nothing for 20+ seconds | Offer TIMEOUT, next driver offered | | |
| TC-30 | FR-13 | Unapproved driver presses Go online | Refused with a message | | |
| TC-31 | FR-13 | Driver tries to go offline during a trip | Refused | | |
| TC-32 | FR-16 | Start Trip, then press it again | Second press refused | | |
| TC-33 | FR-23 | Press Complete before Start | Refused, status unchanged | | |
| TC-34 | FR-17, BR-06 | Complete a 24.7 km trip | Fare 64.81, earning 51.85, driver ONLINE_AVAILABLE | | |
| TC-35 | SD-02 | (automated) failed save on complete | Ride stays IN_PROGRESS, no earning row | | |
| TC-36 | FR-09, BR-05 | Cancel while REQUESTED | Free, offer closed | | |
| TC-37 | BR-05 | Cancel 1 minute after MATCHED | Free, driver freed | | |
| TC-38 | BR-05 | Cancel 3 minutes after MATCHED (`UPDATE rides SET matched_at = NOW() - INTERVAL 180 SECOND`) | Confirmation page with 5.00; after Yes: fee 5.00 recorded | | |
| TC-39 | UC-03 E1 | Cancel during IN_PROGRESS | Refused | | |
| TC-40 | FR-10 | Pay a completed ride | PAID, receipt, rating box | | |
| TC-41 | NFR-10 | Double-click Pay | One payment row only | | |
| TC-42 | BR-07 | Decline 1st attempt, pay 2nd | FAILED then SUCCESS | | |
| TC-43 | BR-07, UC-04 E2 | Decline 3 times | PAYMENT_FAILED; passenger cannot book; admin "Mark settled" unblocks | | |
| TC-44 | FR-11, BR-08 | Rate before paying / rate 9 / rate twice | All refused; one rating 1 to 5 saved | | |
| TC-45 | FR-12 | Open History | Newest first with date, route, fare, status | | |
| TC-46 | FR-18 | Driver Earnings after 2 trips | Today/week/total add up to 80% of fares | | |
| TC-47 | FR-19 | Admin suspends a passenger | Passenger is logged out; cannot log in | | |
| TC-48 | FR-19 | Admin suspends a user with an active ride | Refused | | |
| TC-49 | FR-20 | Admin approves pending driver | Driver can go online | | |
| TC-50 | FR-21 | Filter trips by CANCELLED and a date | Only matching rows | | |
| TC-51 | FR-22 | Admin sets 10.00 and 2.50 | New ride uses them; old ride unchanged | | |
| TC-52 | FR-22 | Admin enters -1, 0, abc, 999 | All refused | | |
| TC-53 | FR-08 | Open ride page after MATCHED | Position and progress change every 3 s | | |
| TC-54 | NFR-02 | `python seed_load.py` then `python measure_performance.py` | Matching under 3000 ms with 50 drivers (record value) | | |
| TC-55 | NFR-03 | Same script | History under 3000 ms with 1,000 rides (record value) | | |
| TC-56 | NFR-08 | Resize browser to 360 px wide on each page | No sideways scrolling | | |
| TC-57 | NFR-09 | Stop and restart `python run.py` during an active ride | Ride state is unchanged | | |
| TC-58 | Security | Submit a POST form without the CSRF token | 400 page | | |
| TC-59 | All | `python -m pytest tests -v` | 64 passed | | |
