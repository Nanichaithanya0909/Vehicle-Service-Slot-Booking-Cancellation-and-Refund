from slot_ops import (
    load_bookings,
    save_bookings,
    book_slot,
    cancel,
    find_booking
)

bookings = load_bookings()


def main():

    while True:

        print("\n===== VEHICLE SERVICE SLOT BOOKING =====")
        print("1. Book Service Slot")
        print("2. Cancel Booking")
        print("3. View All Bookings")
        print("4. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                name = input("Customer Name: ")
                vehicle = input("Vehicle Number: ")
                service = input("Service Type: ")
                paid = float(input("Amount Paid: "))

                if paid <= 0:
                    print("Invalid amount!")
                    continue

                booking_id = "VS" + str(101 + len(bookings))

                booking = book_slot(
                    bookings, booking_id,
                    name, vehicle, service, paid
                )

                print("Booking Successful!")
                print("Booking ID:", booking["id"])

            elif choice == 2:
                booking_id = input("Enter Booking ID: ")
                booking = find_booking(bookings, booking_id)

                if booking is None:
                    print("Booking not found!")
                    continue

                hrs = float(input("Hours before service: "))

                if hrs < 0:
                    print("Invalid hours!")
                    continue

                refund = cancel(booking, hrs)

                if refund == "Invalid":
                    print("Already cancelled!")
                else:
                    save_bookings(bookings)
                    print("Booking Cancelled!")
                    print("Refund: Rs.", refund)

            elif choice == 3:
                for b in bookings:
                    print(b)

            elif choice == 4:
                print("Thank you!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter valid input!")


if __name__ == "__main__":
    main()