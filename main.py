from app.models import TrainingSession, TrainingTracker, InvalidSessionError
from app.storage import save_sessions, load_sessions
from app.analytics import average_accuracy, get_best_session


def show_menu():
    print("\n==============================")
    print("      AI TRAINING TRACKER")
    print("==============================")
    print("1. Add training session")
    print("2. View all sessions")
    print("3. View successful sessions")
    print("4. Show average accuracy")
    print("5. Show best session")
    print("6. Save & Exit")


def main():
    tracker = TrainingTracker()

    for session in load_sessions():
        tracker.add_session(session)

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            try:
                model = input("Model name: ").strip()
                epochs = int(input("Epochs: "))
                accuracy = float(input("Accuracy (0-100): "))
                tracker.add_session(TrainingSession(model, epochs, accuracy))
                print("Session added.")
            except ValueError:
                print("Please enter valid numbers for epochs and accuracy.")
            except InvalidSessionError as error:
                print(f"Invalid session: {error}")

        elif choice == "2":
            if not tracker.sessions:
                print("No sessions found.")
            else:
                for session in tracker.sessions:
                    print(session.info())

        elif choice == "3":
            successful = tracker.get_successful_sessions()
            if not successful:
                print("No successful sessions found.")
            else:
                for session in successful:
                    print(session.info())

        elif choice == "4":
            print(f"Average accuracy: {average_accuracy(tracker.sessions):.2f}%")

        elif choice == "5":
            if not tracker.sessions:
                print("No sessions found.")
            else:
                print("Best session:")
                print(get_best_session(tracker.sessions).info())

        elif choice == "6":
            save_sessions(tracker.sessions)
            print("Sessions saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1-6.")


if __name__ == "__main__":
    main()
