def available_seats(total_seats, booked_seats):
    return [seat for seat in range(1, total_seats + 1) if seat not in booked_seats]


def book_seat(booked_seats, seat, total_seats):
    if seat < 1 or seat > total_seats:
        print(f"Seat {seat} is invalid. Please choose between 1 and {total_seats}.")
    elif seat in booked_seats:
        print(f"Seat {seat} is already booked.")
    else:
        booked_seats.append(seat)
        print(f"Seat {seat} booked successfully.")


def cancel_seat(booked_seats, seat):
    if seat in booked_seats:
        booked_seats.remove(seat)
        print(f"Seat {seat} cancelled successfully.")
    else:
        print(f"Seat {seat} was not booked.")


total_seats = int(input("Enter total number of seats: "))

booked_seats = []
n = int(input("Enter number of already booked seats: "))
for i in range(n):
    seat = int(input(f"Enter booked seat {i+1}: "))
    booked_seats.append(seat)

while True:
    print("\n--- Movie Ticket Booking System ---")
    print("1. Book Seat")
    print("2. Cancel Seat")
    print("3. Show Available Seats")
    print("4. Show Booked Seats")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        seat = int(input("Enter seat number to book: "))
        book_seat(booked_seats, seat, total_seats)

    elif choice == "2":
        seat = int(input("Enter seat number to cancel: "))
        cancel_seat(booked_seats, seat)

    elif choice == "3":
        print("Available seats:", available_seats(total_seats, booked_seats))

    elif choice == "4":
        print("Booked seats:", booked_seats)

    elif choice == "5":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid choice, try again.")
