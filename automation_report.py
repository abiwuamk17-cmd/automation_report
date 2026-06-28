"""
# File: automation_report.py
# Description: Scans a directory, analyzes its contents,
#              identifies old files, and generates a report.
# Assignment Number: 9
# Name: Michael Abiwu
# SID: 2425402790
# Email: abiwuamk17@gmail.com
# Grader: Augustine Buckman
#
# On my honor, Michael Abiwu, this programming assignment is my own work
# and I have not provided this code to any other student.
"""

import os
import datetime


def scan_directory(directory):
    """
    Scans the directory and gathers file statistics.
    """
    counts = {"txt": 0, "py": 0, "csv": 0, "other": 0}
    files = []

    # Verify directory exists before scanning
    if not os.path.exists(directory):
        return files, counts

    for item in os.listdir(directory):
        path = os.path.join(directory, item)
        if os.path.isfile(path):
            files.append((item, path))
            # Correctly extract the extension using [1]
            ext = os.path.splitext(item)[1].lower()
            if ext == ".txt":
                counts["txt"] += 1
            elif ext == ".py":
                counts["py"] += 1
            elif ext == ".csv":
                counts["csv"] += 1
            else:
                counts["other"] += 1

    return files, counts


def analyze_dates(files):
    """
    Determines oldest, newest, and files older than 30 days.
    """
    # Guard clause against crashes on empty folders
    if not files:
        return "None", "None", []

    # Correctly processes tuples using f[1] for the path evaluation
    oldest = min(files, key=lambda f: os.path.getmtime(f[1]))
    newest = max(files, key=lambda f: os.path.getmtime(f[1]))

    cutoff = datetime.datetime.now() - datetime.timedelta(days=30)
    old_files = []

    for name, path in files:
        modified = datetime.datetime.fromtimestamp(os.path.getmtime(path))
        if modified < cutoff:
            old_files.append(name)

    # Return just the string names index [0]
    return oldest[0], newest[0], old_files


def write_report(directory, total, counts, oldest, newest, old_files):
    """
    Writes the automation report to a text file.
    """
    with open("automation_report.txt", "w") as report:
        report.write("AUTOMATION REPORT\n")
        report.write("=================\n\n")
        report.write(f"Directory: {directory}\n\n")
        report.write(f"Total Files: {total}\n")
        report.write(f"Text Files: {counts['txt']}\n")
        report.write(f"Python Files: {counts['py']}\n")
        report.write(f"CSV Files: {counts['csv']}\n")
        report.write(f"Other Files: {counts['other']}\n\n")

        report.write(f"Oldest File: {oldest}\n")
        report.write(f"Newest File: {newest}\n\n")

        report.write("Files older than 30 days:\n")
        if old_files:
            for file in old_files:
                report.write(f"- {file}\n")
        else:
            report.write("- None\n")


def main():
    """
    Main driver function to execute the automation process.
    """
    target_dir = os.getcwd()

    print(f"Scanning directory: {target_dir}...")
    files, counts = scan_directory(target_dir)
    total_files = len(files)

    # Handled empty results gracefully
    oldest, newest, old_files = analyze_dates(files)

    write_report(target_dir, total_files, counts, oldest, newest, old_files)
    print("Report successfully generated as 'automation_report.txt'.")


if __name__ == "__main__":
    main()
