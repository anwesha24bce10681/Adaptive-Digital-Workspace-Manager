from datetime import datetime
import platform
import os

name = ""
goal = ""
notes = ""
workspace = ""

def greeting():
    current_hour = datetime.now().hour

    if 5 <= current_hour < 12:
        return "Good Morning"
    elif 12 <= current_hour < 17:
        return "Good Afternoon"
    elif 17 <= current_hour < 21:
        return "Good Evening"
    else:
        return "Good Night"


def welcome():
    global name

    print("=" * 55)
    print("      ADAPTIVE DIGITAL WORKSPACE MANAGER")
    print("=" * 55)

    name = input("Enter your name: ")

    print(f"\n{greeting()}, {name}!")
    print("Loading your workspace...\n")


def workspace_mode():
    global workspace

    print("\n" + "=" * 55)
    print("WORKSPACE MODE")
    print("=" * 55)

    print("1. Coding")
    print("2. Study")
    print("3. Presentation")
    print("4. Focus")

    choice = input("\nChoose your workspace: ")

    if choice == "1":
        workspace = "Coding"
        print("\n--- Coding Workspace ---")
        print("✓ Open VS Code")
        print("✓ Complete Python Mini Project")
        print("✓ Push project to GitHub")
        print("✓ Commit changes")

    elif choice == "2":
        workspace = "Study"
        print("\n--- Study Workspace ---")
        print("✓ Finish today's notes")
        print("✓ Revise Unit 1")
        print("✓ Practice Python")
        print("✓ Take short breaks")

    elif choice == "3":
        workspace = "Presentation"
        print("\n--- Presentation Workspace ---")
        print("✓ Charge laptop")
        print("✓ Check presentation")
        print("✓ Close background apps")
        print("✓ Test projector")

    elif choice == "4":
        workspace = "Focus"
        print("\n--- Focus Workspace ---")
        print("✓ Turn off notifications")
        print("✓ Keep phone aside")
        print("✓ Set timer")
        print("✓ Stay focused")

    else:
        print("Invalid Choice")


def system_snapshot():

    print("\n" + "=" * 55)
    print("SYSTEM SNAPSHOT")
    print("=" * 55)

    print("Operating System :", platform.system())
    print("OS Version       :", platform.release())
    print("Machine          :", platform.machine())
    print("Processor        :", platform.processor())
    print("Python Version   :", platform.python_version())
    print("Current Date     :", datetime.now().strftime("%d-%m-%Y"))
    print("Current Time     :", datetime.now().strftime("%I:%M:%S %p"))


def daily_goal():
    global goal

    print("\n" + "=" * 55)
    print("DAILY GOAL")
    print("=" * 55)

    goal = input("Enter today's goal: ")

    print("\nGoal Saved Successfully!")


def personal_notes():
    global notes

    print("\n" + "=" * 55)
    print("PERSONAL NOTES")
    print("=" * 55)

    notes = input("Write your notes: ")

    print("\nNotes Saved Successfully!")


def workspace_report():

    report = open("workspace_report.txt", "w")

    report.write("ADAPTIVE DIGITAL WORKSPACE MANAGER\n")
    report.write("=" * 45 + "\n\n")

    report.write(f"Name : {name}\n")
    report.write(f"Greeting : {greeting()}\n")
    report.write(f"Workspace : {workspace}\n")
    report.write(f"Goal : {goal}\n")
    report.write(f"Notes : {notes}\n")
    report.write(f"Date : {datetime.now().strftime('%d-%m-%Y')}\n")
    report.write(f"Time : {datetime.now().strftime('%I:%M %p')}\n")

    report.close()

    print("\nWorkspace Report saved successfully!")
    print("File Name : workspace_report.txt")


def menu():

    while True:

        print("\n" + "=" * 55)
        print("MAIN MENU")
        print("=" * 55)

        print("1. Workspace Mode")
        print("2. System Snapshot")
        print("3. Daily Goal")
        print("4. Personal Notes")
        print("5. Workspace Report")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            workspace_mode()

        elif choice == "2":
            system_snapshot()

        elif choice == "3":
            daily_goal()

        elif choice == "4":
            personal_notes()

        elif choice == "5":
            workspace_report()

        elif choice == "6":
            print("\nThank you for using Adaptive Digital Workspace Manager!")
            break

        else:
            print("\nInvalid Choice. Please try again.")


welcome()
menu()