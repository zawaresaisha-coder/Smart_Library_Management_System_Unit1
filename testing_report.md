# Testing and Debugging Report

| No. | Test | Input / Action | Expected result |
|---:|---|---|---|
| 1 | Add valid student | Unique roll number and valid details | Record added |
| 2 | Duplicate roll number | Reuse an existing roll number | Duplicate error; no new record |
| 3 | Empty roll number | Submit blank roll number | Validation error |
| 4 | Invalid semester | Enter text or zero | Validation error |
| 5 | Valid marks | Marks within 0-100 | Average and grade calculated |
| 6 | Out-of-range marks | Enter -5 or 105 | Validation error |
| 7 | Valid attendance | Attendance from 0-100 | Record accepted |
| 8 | Search existing student | Existing roll number | Student details displayed |
| 9 | Search missing student | Unknown roll number | Not-found message |
| 10 | Display empty list | Choose display before adding records | No-records message |
| 11 | Invalid menu choice | Enter 9 | Invalid-choice message; menu repeats |
| 12 | Exit | Choose option 5 | Goodbye message and clean exit |

## Test execution note
Run `python student_record_system.py` and perform the above cases. Add screenshots of actual execution to the `screenshots/` folder before final submission. Do not mark a test as passed until you have personally run and verified it.
