"""
Weekly Study Time Tracker
-------------------------
A menu-driven console program that records study sessions in study_log.csv,
analyses them with NumPy and Pandas, and draws charts with Matplotlib.

Each session has three fields:
    day      - whole number 1-7 (1 = Monday)
    subject  - text, e.g. Python
    minutes  - positive whole number
"""

import csv
import os

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "study_log.csv"
FIELDS = ["day", "subject", "minutes"]
DAY_NAMES = {1: "Monday", 2: "Tuesday", 3: "Wednesday", 4: "Thursday",
             5: "Friday", 6: "Saturday", 7: "Sunday"}


# ---------------------------------------------------------------- class
class StudySession:
    """One study session: a day, a subject and the minutes studied."""

    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_row(self):
        """Return the session as a list ready to be written to the CSV."""
        return [self.day, self.subject, self.minutes]

    def __str__(self):
        return f"{DAY_NAMES[self.day]:<10} {self.subject:<12} {self.minutes:>4} min"


# ----------------------------------------------------------- validation
def read_day(text):
    """Convert text to a day number 1-7, or raise ValueError."""
    try:
        day = int(text)
    except ValueError:
        raise ValueError("Day must be a whole number from 1 to 7.")
    if not 1 <= day <= 7:
        raise ValueError("Day must be between 1 (Monday) and 7 (Sunday).")
    return day


def read_subject(text):
    """Clean up the subject text, or raise ValueError if it is empty."""
    text = str(text).strip()
    if text == "" or text.lower() == "nan":
        raise ValueError("Subject cannot be empty.")
    return text.title()


def read_minutes(text):
    """Convert text to a positive whole number, or raise ValueError."""
    try:
        minutes = int(text)
    except ValueError:
        raise ValueError("Minutes must be a whole number (for example 45).")
    if minutes <= 0:
        raise ValueError("Minutes must be greater than zero.")
    return minutes


# ------------------------------------------------------------ CSV files
def load_sessions():
    """Read study_log.csv and return a list of StudySession objects.
    Raises FileNotFoundError if the file does not exist."""
    sessions = []
    with open(CSV_FILE, newline="") as file:
        reader = csv.DictReader(file)
        for line_no, row in enumerate(reader, start=2):
            try:
                sessions.append(StudySession(read_day(row["day"]),
                                             read_subject(row["subject"]),
                                             read_minutes(row["minutes"])))
            except (ValueError, KeyError, TypeError) as error:
                print(f"  (Skipped bad CSV line {line_no}: {error})")
    return sessions


def save_session(session):
    """Append one session to study_log.csv (creates the file if needed)."""
    needs_header = not os.path.exists(CSV_FILE) or os.path.getsize(CSV_FILE) == 0
    with open(CSV_FILE, "a", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        if needs_header:
            writer.writerow(FIELDS)
        writer.writerow(session.to_row())


def load_dataframe():
    """Read the CSV with Pandas. Returns None (after printing a message)
    if the file is missing, unreadable or has no sessions."""
    try:
        df = pd.read_csv(CSV_FILE)
    except FileNotFoundError:
        print(f"Error: '{CSV_FILE}' was not found. Add a session first (option 1).")
        return None
    except pd.errors.EmptyDataError:
        print(f"Error: '{CSV_FILE}' is empty. Add a session first (option 1).")
        return None
    except pd.errors.ParserError:
        print(f"Error: '{CSV_FILE}' could not be read. Check its format.")
        return None

    if df.empty or not set(FIELDS).issubset(df.columns):
        print("There are no valid study sessions yet. Add one with option 1.")
        return None
    return df


# --------------------------------------------------------- menu options
def add_session():
    """Option 1: ask for a session, validate it, save it."""
    print("\n--- Add a study session ---")
    try:
        day = read_day(input("Day (1=Mon ... 7=Sun): "))
        subject = read_subject(input("Subject: "))
        minutes = read_minutes(input("Minutes studied: "))
        save_session(StudySession(day, subject, minutes))
        print(f"Saved: {DAY_NAMES[day]}, {subject}, {minutes} minutes.")
    except ValueError as error:
        print(f"Invalid entry: {error} Session not saved.")
    except OSError as error:
        print(f"Could not write to '{CSV_FILE}': {error}")


def view_sessions():
    """Option 2: show every saved session."""
    print("\n--- Saved study sessions ---")
    try:
        sessions = load_sessions()
    except FileNotFoundError:
        print(f"Error: '{CSV_FILE}' was not found. Add a session first (option 1).")
        return
    if not sessions:
        print("No sessions saved yet.")
        return
    print(f"{'No.':<4} {'Day':<10} {'Subject':<12} {'Time':>8}")
    for number, session in enumerate(sessions, start=1):
        print(f"{number:<4} {session}")
    print(f"\n{len(sessions)} session(s) saved.")


def show_summary():
    """Option 3: NumPy statistics and Pandas grouped totals."""
    print("\n--- Study summary ---")
    df = load_dataframe()
    if df is None:
        return

    minutes = df["minutes"].to_numpy()          # NumPy array
    print(f"Total study time     : {np.sum(minutes)} minutes")
    print(f"Average per session  : {np.mean(minutes):.1f} minutes")
    print(f"Longest session      : {np.max(minutes)} minutes")

    by_subject = df.groupby("subject")["minutes"].sum().sort_values(ascending=False)
    print("\nTotal minutes by subject:")
    print(by_subject.to_string())

    by_day = df.groupby("day")["minutes"].sum().sort_index()
    by_day.index = [f"{d} ({DAY_NAMES[d]})" for d in by_day.index]
    print("\nTotal minutes by day:")
    print(by_day.to_string())


def show_charts():
    """Option 4: bar chart by subject, line chart by day (saved as PNG)."""
    print("\n--- Charts ---")
    df = load_dataframe()
    if df is None:
        return

    # Chart 1: bar chart - total minutes by subject
    by_subject = df.groupby("subject")["minutes"].sum().sort_values(ascending=False)
    plt.figure(figsize=(7, 4.5))
    bars = plt.bar(by_subject.index, by_subject.values,
                   color=["#4c78a8", "#f58518", "#54a24b", "#e45756"][:len(by_subject)])
    plt.bar_label(bars)
    plt.title("Total Study Minutes by Subject")
    plt.xlabel("Subject")
    plt.ylabel("Total minutes")
    plt.tight_layout()
    plt.savefig("chart_by_subject.png", dpi=150)

    # Chart 2: line chart - total minutes by recorded day, in day order
    by_day = df.groupby("day")["minutes"].sum().sort_index()
    labels = [DAY_NAMES[d][:3] for d in by_day.index]
    plt.figure(figsize=(7, 4.5))
    plt.plot(labels, by_day.values, marker="o", color="#4c78a8", linewidth=2)
    for label, value in zip(labels, by_day.values):
        plt.annotate(str(value), (label, value), textcoords="offset points",
                     xytext=(0, 8), ha="center")
    plt.title("Total Study Minutes by Day")
    plt.xlabel("Day of the week")
    plt.ylabel("Total minutes")
    plt.margins(y=0.15)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig("chart_by_day.png", dpi=150)

    print("Saved chart_by_subject.png and chart_by_day.png")
    if "agg" not in plt.get_backend().lower():   # only show a window if possible
        plt.show()
    plt.close("all")


# ------------------------------------------------------------- main menu
def show_menu():
    print("\n===== Weekly Study Time Tracker =====")
    print("1. Add a study session")
    print("2. View saved sessions")
    print("3. Show summary")
    print("4. Display charts")
    print("5. Exit")


def main():
    # Show how many records were saved by earlier runs
    try:
        print(f"Welcome back! {len(load_sessions())} saved session(s) found in {CSV_FILE}.")
    except FileNotFoundError:
        print(f"Welcome! No '{CSV_FILE}' yet - it will be created when you add a session.")

    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            show_charts()
        elif choice == "5":
            print("Goodbye! Keep studying!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
