import sys

from booking_system import BookingSystem
from exceptions import RoomNotFoundError, TimeslotAlreadyBookedError, RoomAlreadyExistsError


def print_menu():
    print("\nClassroom Booking System")
    print("1. Create new room")
    print("2. Book room for an hour")
    print("3. Find rooms")
    print("4. View room bookings")
    print("5. Save and exit")
    print("6. Exit without saving")


def safe_int_input(prompt: str) -> int:
    while True:
        val = input(prompt).strip()
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid number.")


def main():
    system = BookingSystem()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            room_no = input("Room id: ").strip()
            building = input("Building: ").strip()
            capacity = safe_int_input("Capacity: ")
            try:
                system.create_room(room_no, building, capacity)
                print(f"Added room {room_no}")
            except RoomAlreadyExistsError as e:
                print("Error:", e)

        elif choice == "2":
            room_no = input("Room id to book: ").strip()
            hour = safe_int_input("Hour (0-23): ")
            if hour < 0 or hour > 23:
                print("Invalid hour range")
                continue
            try:
                system.book_room(room_no, hour)
                print(f"Booked {room_no} at {hour}:00")
            except (RoomNotFoundError, TimeslotAlreadyBookedError) as e:
                print("Error:", e)

        elif choice == "3":
            building = input("Filter building (Enter to skip): ").strip() or None
            min_cap_input = input("Minimum capacity (Enter to skip): ").strip()
            min_cap = int(min_cap_input) if min_cap_input else None
            free_hour_input = input("Free at hour (0-23, Enter to skip): ").strip()
            free_hour = int(free_hour_input) if free_hour_input else None

            rooms = system.find_rooms(building=building, min_capacity=min_cap, free_at_hour=free_hour)
            if not rooms:
                print("No matching rooms found.")
            else:
                for r in rooms:
                    print(f"{r.room_no} | {r.building} | cap={r.capacity} | booked={r.booked_hours_as_str() or 'None'}")

        elif choice == "4":
            room_no = input("Room id: ").strip()
            try:
                r = system.view_bookings(room_no)
                print(f"Room: {r.room_no}, Building: {r.building}, Capacity: {r.capacity}")
                print(f"Booked hours: {r.booked_hours_as_str() or 'None'}")
            except RoomNotFoundError as e:
                print("Error:", e)

        elif choice == "5":
            system.save_to_csv()
            print("Saved and exiting.")
            sys.exit(0)

        elif choice == "6":
            print("Exiting without saving.")
            sys.exit(0)

        else:
            print("Invalid option.")


if __name__ == "__main__":
    main()
