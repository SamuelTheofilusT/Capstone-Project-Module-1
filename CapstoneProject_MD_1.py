# ==============================================================================
# CAPSTONE PROJECT MODULE 1: SPORT FIELD BOOKING SYSTEM
# ==============================================================================

# ==================================
# DATA INITIALIZATION
# ==================================

booking_data = []


sport_fields = {
    "1": {"name": "Futsal", "price": 150000},
    "2": {"name": "Badminton", "price": 65000},
    "3": {"name": "Padel", "price": 120000},
    "4": {"name": "Tennis", "price": 90000}
}

next_booking_id = 1

# =================
# MAIN PROGRAM
# =================

def main():

    while True:

        print("\n")
        print("=" * 40)
        print("          WELCOME TO PLAYHUB")
        print("      SPORTS FIELD BOOKING SYSTEM")
        print("=" * 40)

        print("1. Create Booking")
        print("2. View / Search Booking")
        print("3. Update Booking")
        print("4. Delete Booking")
        print("5. Check Availability")
        print("6. Payment Summary")
        print("7. Exit")

        print("=" * 40)

        choice = input("Choose menu option: ")

        if choice == "1":
            create_booking()

        elif choice == "2":
            read_booking()

        elif choice == "3":
            update_booking()

        elif choice == "4":
            delete_booking()

        elif choice == "5":
            availability_menu()

        elif choice == "6":
            payment_summary()

        elif choice == "7":
            print("\nThank you for using PLAYHUB!")
            print("Stay active, Have a great day!")
            break

        else:
            print("\nInvalid option! Please try again.")


# HELPER FUNCTION

def get_integer(message, minimum, maximum):

    while True:
        try:
            value = int(input(message))

            if minimum <= value <= maximum:
                return value

            else:
                print("Please enter a number within the range.")

        except ValueError:
            print("Invalid input! Please enter a number.")


def choose_sport():

    print("\n===== SPORT FIELD =====")

    for key, value in sport_fields.items():
        print(f"{key}. {value['name']} - Rp{value['price']:,}/hour")

    while True:
        choice = input("Choose sport: ")

        if choice in sport_fields:
            sport = sport_fields[choice]["name"]
            price = sport_fields[choice]["price"]

            return sport, price

        else:
            print("Invalid sport selection!")


def find_booking(booking_id):

    for data in booking_data:

        if data["booking_id"] == booking_id:
            return data

    return None


def display_booking(data):

    print("\n========== BOOKING DETAILS ==========")

    print("Booking ID :", data["booking_id"])
    print("Customer   :", data["customer"])
    print("Sport      :", data["sport"])
    print("Date       :", data["date"])
    print("Start Time :", f"{data['start']:02d}:00")
    print("Duration   :", data["duration"], "hour(s)")
    print("End Time   :", f"{data['start'] + data['duration']:02d}:00")
    print("Price      :", f"Rp{data['price']:,}")
    print("Payment    :", data["payment"])

    print("=====================================")


def check_availability(sport, date, start, duration, exclude_id=None):

    end = start + duration

    for data in booking_data:

        if data["booking_id"] == exclude_id:
            continue

        if data["sport"] == sport and data["date"] == date:

            existing_start = data["start"]
            existing_end = existing_start + data["duration"]

            if start < existing_end and existing_start < end:
                return False

    return True

#---------------------------------------------------------------------------------

#=====================
# CREATE FUNCTION
#=====================

def create_booking():

    global next_booking_id

    print("\n========== CREATE BOOKING ==========")

    customer = input("Enter customer name: ")

    while customer.strip() == "":
        print("Customer name cannot be empty!")
        customer = input("Enter customer name: ")

    sport, rate = choose_sport()

    date = input("Enter booking date (DD-MM-YYYY): ")

    while date.strip() == "":
        print("Date cannot be empty!")
        date = input("Enter booking date (DD-MM-YYYY): ")

    start = get_integer("Enter start hour (8-21): ", 8, 21)

    duration = get_integer("Enter duration (1-4 hours): ", 1, 4)

    if start + duration > 22:
        print("Booking must finish by 22:00!")
        return

    available = check_availability(sport, date, start, duration)

    if not available:
        print("Sorry! This schedule is already booked.")
        return

    total_price = rate * duration

    booking_id = f"BK{next_booking_id:03d}"

    print("\n========== BOOKING SUMMARY ==========")
    print("Booking ID :", booking_id)
    print("Customer   :", customer)
    print("Sport      :", sport)
    print("Date       :", date)
    print("Time       :", f"{start:02d}:00")
    print("Duration   :", duration, "hour(s)")
    print("Total      :", f"Rp{total_price:,}")

    confirm = input("\nConfirm booking? (yes/no): ").lower()

    if confirm == "yes":

        new_booking = {
            "booking_id": booking_id,
            "customer": customer,
            "sport": sport,
            "date": date,
            "start": start,
            "duration": duration,
            "price": total_price,
            "payment": "Unpaid"
        }

        booking_data.append(new_booking)

        next_booking_id += 1

        print("Booking successfully created!")

    else:
        print("Booking cancelled.")

#------------------------------------------------------------------------

#=====================
# READ FUNCTION
#=====================

def read_booking():

    while True:

        print("\n========== READ BOOKING ==========")
        print("1. View All Bookings")
        print("2. Search Booking")
        print("3. Back to Main Menu")

        choice = input("Choose option: ")

        if choice == "1":

            if len(booking_data) == 0:
                print("No booking data available.")

            else:
                for data in booking_data:
                    display_booking(data)

        elif choice == "2":

            booking_id = input("Enter Booking ID: ").upper()

            data = find_booking(booking_id)

            if data is not None:
                display_booking(data)

            else:
                print("Booking ID not found!")

        elif choice == "3":
            break

        else:
            print("Invalid option!")

#------------------------------------------------------------------------

#=====================
# UPDATE FUNCTION
#=====================

def update_booking():

    print("\n========== UPDATE BOOKING ==========")

    booking_id = input("Enter Booking ID: ").upper()

    data = find_booking(booking_id)

    if data is None:
        print("Booking ID not found!")
        return

    display_booking(data)

    confirm = input("\nContinue update? (yes/no): ").lower()

    if confirm != "yes":
        print("Update cancelled.")
        return

    print("\nEnter New Booking Information")

    customer = input("Enter new customer name: ")

    while customer.strip() == "":
        print("Customer name cannot be empty!")
        customer = input("Enter new customer name: ")

    sport, rate = choose_sport()

    date = input("Enter new booking date: ")

    while date.strip() == "":
        print("Date cannot be empty!")
        date = input("Enter new booking date: ")

    start = get_integer("Enter new start hour (8-21): ", 8, 21)

    duration = get_integer("Enter new duration (1-4): ", 1, 4)

    if start + duration > 22:
        print("Booking must finish by 22:00!")
        return

    available = check_availability(
        sport, date, start, duration, exclude_id=booking_id
    )

    if not available:
        print("This schedule is already booked!")
        return

    total_price = rate * duration

    confirm_update = input("\nSave changes? (yes/no): ").lower()

    if confirm_update == "yes":

        data["customer"] = customer
        data["sport"] = sport
        data["date"] = date
        data["start"] = start
        data["duration"] = duration
        data["price"] = total_price
        data["payment"] = "Unpaid"

        print("Booking successfully updated!")

    else:
        print("Update cancelled.")

#------------------------------------------------------------------------

#=====================
# DELETE FUNCTION
#=====================

def delete_booking():

    print("\n========== DELETE BOOKING ==========")

    booking_id = input("Enter Booking ID: ").upper()

    data = find_booking(booking_id)

    if data is None:
        print("Booking ID not found!")
        return

    display_booking(data)

    confirm = input("\nConfirm deletion? (yes/no): ").lower()

    if confirm == "yes":

        booking_data.remove(data)

        print("Booking successfully deleted!")

    else:
        print("Deletion cancelled.")

#------------------------------------------------------------------------

#=====================
# ADDITIONAL FUCTION
#=====================

# TO CHECK AVAILABILITY 

def availability_menu():

    print("\n========== CHECK AVAILABILITY ==========")

    sport, rate = choose_sport()

    date = input("Enter booking date (DD-MM-YYYY): ")

    while date.strip() == "":
        print("Date cannot be empty!")
        date = input("Enter booking date: ")

    start = get_integer("Enter start hour (8-21): ", 8, 21)

    duration = get_integer("Enter duration (1-4 hours): ", 1, 4)

    if start + duration > 22:
        print("Booking must finish by 22:00!")
        return

    available = check_availability(sport, date, start, duration)

    if available:
        print("\nThe selected schedule is AVAILABLE.")

    else:
        print("\nSorry! The selected schedule is NOT AVAILABLE.")

#------------------------------------------------------------------------

# PAYMENT SUMMARY

def payment_summary():

    print("\n========== PAYMENT SUMMARY ==========")

    booking_id = input("Enter Booking ID: ").upper()

    data = find_booking(booking_id)

    if data is None:
        print("Booking ID not found!")
        return

    display_booking(data)

    if data["payment"] == "Paid":
        print("\nThis booking has already been paid.")

    else:
        confirm = input("\nConfirm payment? (yes/no): ").lower()

        if confirm == "yes":

            data["payment"] = "Paid"

            print("Payment successfully completed!")

        else:
            print("Payment cancelled.")

main()
#------------------------------------------------------------------------

