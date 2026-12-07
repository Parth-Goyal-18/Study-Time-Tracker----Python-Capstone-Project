# Weekly Study Time Tracker

A menu-driven Python program that tracks a student's study time over one week.
Everything runs from one file: `study_tracker.py`.

## 1. Program Plan

**Record fields (one study session)**

| Field | Type | Rule |
|-------|------|------|
| `day` | integer | 1-7 (1 = Monday ... 7 = Sunday) |
| `subject` | text | cannot be empty (stored in Title Case, e.g. `Python`) |
| `minutes` | integer | positive whole number |

**Design**

- `StudySession` class: constructor `__init__(day, subject, minutes)`, plus `to_row()` and `__str__()`.
- Validation functions: `read_day()`, `read_subject()`, `read_minutes()` raise `ValueError` with a clear message.
- File functions: `load_sessions()`, `save_session()`, `load_dataframe()` (CSV storage in `study_log.csv`).
- Menu functions: `add_session()`, `view_sessions()`, `show_summary()`, `show_charts()`.
- `main()` shows the menu in a `while True` loop and uses `if / elif / else` to run the chosen option.

**Menu**

```
1. Add a study session
2. View saved sessions
3. Show summary
4. Display charts
5. Exit
```

## 2. Setup and Run Instructions

Requires Python 3.9+.

```bash
pip install numpy pandas matplotlib
python study_tracker.py
```

Run the program from the project folder so it finds `study_log.csv`.
Saved sessions are shown again whenever you restart the program (option 2).
Option 4 saves `chart_by_subject.png` and `chart_by_day.png` and also opens them in a window if your computer has a display.
To re-run the three tests: `bash run_tests.sh`

## 3. Sample CSV (`study_log.csv`)

12 sessions, 3 subjects (Python, Math, English), 5 days (Mon, Tue, Wed, Fri, Sat).

```
day,subject,minutes
1,Python,45
1,Math,30
2,English,40
2,Python,60
3,Math,50
3,Python,35
5,English,25
5,Math,45
5,Python,90
6,English,30
6,Math,60
6,Python,20
```

## 4. Study Time Analysis (option 3 output)

```
Total study time     : 530 minutes
Average per session  : 44.2 minutes
Longest session      : 90 minutes

Total minutes by subject:
Python     250
Math       185
English     95

Total minutes by day:
1 (Monday)        75
2 (Tuesday)      100
3 (Wednesday)     85
5 (Friday)       160
6 (Saturday)     110
```

NumPy (`to_numpy()`, `np.sum`, `np.mean`, `np.max`) gives the three statistics.
Pandas (`read_csv`, `groupby`) gives the grouped totals.

## 5. Charts (option 4)

Bar chart - total minutes by subject:

![Bar chart](chart_by_subject.png)

Line chart - total minutes by recorded day, in day order:

![Line chart](chart_by_day.png)

## 6. Test Results

All errors are handled with `try / except` and a clear message; the program never crashes.

```
NOTE: input is piped in, so the typed answers do not appear after the prompts.

TEST 1 - Valid entry: day 4, subject 'math', 40 minutes, then view sessions
Typed: 1, 4, math, 40, 2, 5
------------------------------------------------------------
Welcome back! 12 saved session(s) found in study_log.csv.
Choose an option (1-5): 
--- Add a study session ---
Day (1=Mon ... 7=Sun): Subject: Minutes studied: Saved: Thursday, Math, 40 minutes.
Choose an option (1-5): 
--- Saved study sessions ---
No.  Day        Subject          Time
1    Monday     Python         45 min
2    Monday     Math           30 min
3    Tuesday    English        40 min
4    Tuesday    Python         60 min
5    Wednesday  Math           50 min
6    Wednesday  Python         35 min
7    Friday     English        25 min
8    Friday     Math           45 min
9    Friday     Python         90 min
10   Saturday   English        30 min
11   Saturday   Math           60 min
12   Saturday   Python         20 min
13   Thursday   Math           40 min
13 session(s) saved.
Choose an option (1-5): Goodbye! Keep studying!

Last line of study_log.csv -> 4,Math,40


TEST 2 - Invalid entries: minutes 'abc', -5, 0, and day 9
Typed: (1,2,Python,abc) (1,2,Python,-5) (1,2,Python,0) (1,9) then 5
------------------------------------------------------------
Welcome back! 12 saved session(s) found in study_log.csv.
Choose an option (1-5): 
--- Add a study session ---
Day (1=Mon ... 7=Sun): Subject: Minutes studied: Invalid entry: Minutes must be a whole number (for example 45). Session not saved.
Choose an option (1-5): 
--- Add a study session ---
Day (1=Mon ... 7=Sun): Subject: Minutes studied: Invalid entry: Minutes must be greater than zero. Session not saved.
Choose an option (1-5): 
--- Add a study session ---
Day (1=Mon ... 7=Sun): Subject: Minutes studied: Invalid entry: Minutes must be greater than zero. Session not saved.
Choose an option (1-5): 
--- Add a study session ---
Day (1=Mon ... 7=Sun): Invalid entry: Day must be between 1 (Monday) and 7 (Sunday). Session not saved.
Choose an option (1-5): Goodbye! Keep studying!

Lines in study_log.csv afterwards -> 13 (header + 12 samples, nothing was saved)


TEST 3 - Missing CSV file: options 2, 3, 4, then add a session (creates the file)
Typed: 2, 3, 4, 1, 1, Python, 45, 2, 5
------------------------------------------------------------
Welcome! No 'study_log.csv' yet - it will be created when you add a session.
Choose an option (1-5): 
--- Saved study sessions ---
Error: 'study_log.csv' was not found. Add a session first (option 1).
Choose an option (1-5): 
--- Study summary ---
Error: 'study_log.csv' was not found. Add a session first (option 1).
Choose an option (1-5): 
--- Charts ---
Error: 'study_log.csv' was not found. Add a session first (option 1).
Choose an option (1-5): 
--- Add a study session ---
Day (1=Mon ... 7=Sun): Subject: Minutes studied: Saved: Monday, Python, 45 minutes.
Choose an option (1-5): 
--- Saved study sessions ---
No.  Day        Subject          Time
1    Monday     Python         45 min
1 session(s) saved.
Choose an option (1-5): Goodbye! Keep studying!

study_log.csv was created and contains:
day,subject,minutes
1,Python,45

```

| Test | Input | Result |
|------|-------|--------|
| 1. Valid entry | Day 4, math, 40 | Saved as `4,Math,40`; shows in the list (13 sessions) |
| 2. Invalid minutes | `abc`, `-5`, `0` (and day `9`) | Clear error message each time; nothing saved |
| 3. Missing CSV | file deleted/absent | Options 2, 3, 4 print "file was not found"; adding a session creates the file |

## 7. Observations

1. **Python gets the most study time.** It has 250 of the 530 total minutes (about 47%), almost three times English (95 minutes). English is the subject that needs more time.
2. **Study time peaked on Friday and has gaps.** Friday has 160 minutes, the highest of the week, while Monday is the lowest at 75. There are no sessions on Thursday or Sunday, so study time is uneven and concentrated at the end of the week.
