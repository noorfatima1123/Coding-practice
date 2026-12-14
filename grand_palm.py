next_room_number=101
def main():
# ---------------------------------------------------------------

    room_numbers = []
    room_types = []
    floor_numbers = []
    nightly_rates = []
    guest_names = []
    guest_cnics = []
    guest_phones = []
    guest_emails = []
    nights_booked = []
    service_charges = []
    amounts_paid = []
    booking_codes = []
    room_statuses = []
    stay_logs = []

    while True:
        print("---- GRAND PALM HOTEL — FRONT DESK----")
        print("What action do you want to perform?")
        print("1. Register New Room")
        print("2. Decommission Room")
        print("3. Check In Guest")
        print("4. Check Out Guest")
        print("5. Extend Stay")
        print("6. Update Room Record")
        print("7. Find Room")
        print("8. Settle Payment")
        print("9. Add Room Service Charge")
        print("10. View Stay Log")
        print("11. List All Rooms")
        print("12. Apply Seasonal Discount")
        print("13. Reset Booking Code")
        print("14. Close Front Desk")
        action = input("Enter action number: ").strip()
        match action:
            case "1":
                register_new_room(room_numbers, guest_names, room_types, guest_cnics,
                                  guest_phones, guest_emails, nights_booked,
                                  service_charges, amounts_paid, booking_codes,
                                  room_statuses, stay_logs, floor_numbers, nightly_rates)
            case "2":
                decomission_room(room_numbers, room_types, floor_numbers, nightly_rates,
                                 guest_cnics, guest_names, guest_phones, guest_emails,
                                 nights_booked, booking_codes, room_statuses,
                                 amounts_paid, service_charges, stay_logs)
            case "3":
                check_in(room_numbers, guest_names, guest_cnics, guest_phones,
                         guest_emails, nights_booked, booking_codes, amounts_paid,
                         room_statuses, stay_logs)
            case "4":
                check_out(room_numbers, booking_codes, room_statuses, nights_booked,
                          service_charges, amounts_paid, stay_logs,
                          guest_names, guest_cnics, guest_phones, guest_emails)
            case "5":
                extend_stay(room_numbers, booking_codes, nights_booked,
                            stay_logs, room_statuses)
            case "6":
                update_room_record(room_numbers, room_statuses, stay_logs,
                                   nights_booked, service_charges, room_types,
                                   guest_names, guest_cnics, guest_emails,
                                   guest_phones, amounts_paid)
            case "7":
                search_room(room_numbers, guest_names, room_types, guest_cnics,
                            guest_phones, guest_emails, nights_booked, service_charges,
                            amounts_paid, booking_codes, room_statuses, stay_logs,
                            floor_numbers, nightly_rates)
            case "8":
                settle_payment(room_numbers, room_statuses, nights_booked,
                               service_charges, amounts_paid, stay_logs)
            case "9":
                add_service_charge(room_numbers, room_statuses, room_types,
                                   service_charges, stay_logs)
            case "10":
                view_stay_log(stay_logs, room_numbers)
            case "11":
                list_all_rooms(room_numbers, guest_names, room_types,
                        guest_cnics, guest_phones, guest_emails,
                        nights_booked, service_charges, amounts_paid,
                        booking_codes, room_statuses, stay_logs,
                        floor_numbers, nightly_rates)
            case "12":
                apply_seasonal_discount(room_numbers, booking_codes, room_statuses, room_types,
                            nightly_rates, nights_booked, service_charges,
                            amounts_paid, stay_logs)
            case "13":
                reset_booking_code(booking_codes, room_numbers, room_statuses, stay_logs)
            case "14":
                print("Goodbye!")
                break
            case _:
                print("Please enter a valid number")
    #---------------------------------------------------------------
    # Small Helpers
    #---------------------------------------------------------------
    def money(prompt):
        if prompt==int(prompt):
            return str(int(prompt))
        return str(prompt)

    # ---------------------------------------------------------------
    # check_* 
    # ---------------------------------------------------------------
    def check_name(value):
        if value=="":
            return False
        for ch in value:
            if ch.isdigit():
                return False
        return True

    
    def check_cnic(value):
        return len(value) == 13 and value.isdigit()


    def check_phone(value):
        return len(value) == 11 and value.isdigit() and value.startswith("0")


    def check_email(value):
        return "@" in value and value.endswith(".com") and " " not in value


    def check_code(value):
        return len(value) == 4 and value.isdigit()


    def check_room_type(value):
        return value.lower() in ["standard", "deluxe", "suite"]


    # ---------------------------------------------------------------
    # ask_* : 
    # ---------------------------------------------------------------
    def ask_amount(label):
        while True:
            value = input(label).strip()
            if value.replace(".", "", 1).isdigit() and float(value) > 0:
                return float(value)
            print("Invalid input! Please enter a positive number!")


    def ask_whole(label, low, high):
        while True:
            value = input(label).strip()
            if value.isdigit() and low <= int(value) <= high:
                return int(value)
            print(f"Please enter a whole number between {low} and {high}!")

    def ask_valid(label):
        while True:
            value = input(label).strip()
            if check_name(value):
                return value
            print("Name cannot be empty or contain digits!")

    def ask_cnic(label):
        while True:
            value=input(label).strip()
            if check_cnic(value):
                return value
            print("Invalid CNIC! Enter exactly 13 digits.")

    def ask_phone(label):
        while True:
            value=input(label).strip()
            if check_phone(value):
                return value
            print("Invalid phone! Enter 11 digits starting with 0.")

    def ask_email(label):
        while True:
            value=input(label).strip()
            if check_email(value):
                return value
            print("Invalid email! It needs '@' and must end with .com")

    def ask_new_code(label):
        while True:
            value = input(label).strip()
            if check_code(value):
                return value
            print("Invalid code! Enter exactly 4 digits.")

    def ask_room_type(label):
        while True:
            value = input(label).strip()
            if check_room_type(value):
                return value.lower().capitalize()
            print("Room type must be Standard, Deluxe or Suite!")

    def ask_code(booking_codes, i, label):
        while True:
            value = input(label).strip()
            if value == booking_codes[i]:
                return value
            print("Incorrect booking code! Try again.")

    def ask_rate(label, room_type):
        floor=min_rate(room_type)
        while True:
            rate=ask_amount(label)
            if rate>=floor:
                return rate
            print(f"A {room_type} room rate must be at least {floor}!")

    def find_room(room_numbers, no):
        for i in range(len(room_numbers)):
            if room_numbers[i] == no:
                return i
        return -1

    def ask_room(room_numbers):
        no=ask_whole("Enter room number: ", 1, 99999)
        i=find_room(room_numbers, no)
        if i==-1:
            print("No room with that number")
        return i

    def ask_name(label):
        while True:
            value=input(label).strip()
            if check_name(value):
                return value
            print("Invalid name!  Name cannot be empty or contain digits")


    def show_room(room_number, guest_name, room_type, guest_cnic, guest_phone,
                  guest_email, night_booked, service_charge, amount_paid,
                  booking_code, room_status, stay_log, floor_number, nightly_rate):
        print(f"\n--- Room Number {room_number} ---")
        print(f"Floor Number: {floor_number}")
        print(f"Name: {guest_name}")
        print(f"CNIC: {guest_cnic}")
        print(f"Phone Number: {guest_phone}")
        print(f"Email: {guest_email}")
        print(f"Room Type: {room_type}")
        print(f"Nights Booked: {night_booked}")
        print(f"Room Status: {room_status}")
        print(f"Service charges: {service_charge}")
        print(f"Nightly rate: {nightly_rate}")
        print(f"Amount paid: {amount_paid}")
        print(f"Booking code: {booking_code}")
        print("Stay Logs:")
        for line in stay_log:
            print(f"  - {line}")




    # ---------------------------------------------------------------
    # Rooms / billing helpers
    # ---------------------------------------------------------------
    

    def min_rate(room_type):
        if room_type=="standard":
            return 3000
        elif room_type=="deluxe":
            return 6000
        return 12000
    def ask_rate(label, room_type):
        floor = min_rate(room_type)
        while True:
            rate = ask_amount(label)
            if rate >= floor:
                return rate
            print(f"A {room_type} room rate must be at least {floor}!") 
    def total_due(nights, rate, service):
        return nights * rate + service


    # ---------------------------------------------------------------
    # Menu actions
    # ---------------------------------------------------------------
    def register_new_room(room_numbers, guest_names, room_types, guest_cnics,
                          guest_phones, guest_emails, nights_booked,
                          service_charges, amounts_paid, booking_codes,
                          room_statuses, stay_logs, floor_numbers, nightly_rates):
        quantity = ask_whole("How many rooms do you want to book? ", 1, 100)
        global next_room_number
        for _ in range(quantity):
            print(f"\nNew room {next_room_number}")
            room_type = ask_room_type("Room type (Standard/Deluxe/Suite): ")
            floor = ask_whole("Floor (1-10): ", 1, 10)
            rate = ask_rate("Nightly rate: ", room_type)
    
            room_numbers.append(next_room_number)
            room_types.append(room_type)
            floor_numbers.append(floor)
            nightly_rates.append(rate)
            guest_names.append("")
            guest_cnics.append("")
            guest_phones.append("")
            guest_emails.append("")
            nights_booked.append(0)
            service_charges.append(0)
            amounts_paid.append(0)
            booking_codes.append("")
            room_statuses.append("Vacant")
            stay_logs.append([f"Room registered | Type: {room_type} | Rate: {money(rate)}"])
            print(f"Room {next_room_number} registered on floor {floor}.")
            next_room_number += 1

    def decomission_room(room_numbers, room_types, floor_numbers, nightly_rates,
                         guest_cnics, guest_names, guest_phones, guest_emails,
                         nights_booked, booking_codes, room_statuses,
                         amounts_paid, service_charges, stay_logs):
        index = ask_room(room_numbers)
        if index == -1:
            return
        if room_statuses[index] != "Vacant":
            print("Guest must check out before the room can be decommissioned!")
            return
        closed_room = room_numbers[index]
        room_numbers.pop(index)
        room_types.pop(index)
        floor_numbers.pop(index)
        nightly_rates.pop(index)
        guest_names.pop(index)
        guest_cnics.pop(index)
        guest_phones.pop(index)
        guest_emails.pop(index)
        nights_booked.pop(index)
        booking_codes.pop(index)
        room_statuses.pop(index)
        amounts_paid.pop(index)
        service_charges.pop(index)
        stay_logs.pop(index)
        print(f"Room {closed_room} is now decommissioned!")


    def check_in(room_numbers, guest_names, guest_cnics, guest_phones,
                 guest_emails, nights_booked, booking_codes, amounts_paid,
                 room_statuses, stay_logs):
        index = ask_room(room_numbers)
        if index ==-1:
            return
        if room_statuses[index] != "Vacant":
            print("Guest is already checked in!")
            return

        name=ask_name("Name: ")
        cnic=ask_cnic("CNIC: ")
        email=ask_email("Email: ")
        phone=ask_phone("Phone Number: ")
        nights=ask_whole("Enter nights: ", 1, 30)
        rate=nightly_rates[index]
        total=rate*nights
        while True:
            advance = ask_amount(f"Advance payment (at least {money(rate)}): ")
            if advance < rate:
                print(f"Advance must cover at least one night ({money(rate)})!")
            elif advance > total:
                print(f"Advance cannot be more than the total due ({money(total)})!")
            else:
                break
        code = ask_new_code("Booking code (4 digits): ")

        guest_names[index] = name
        guest_cnics[index] = cnic
        guest_phones[index] = phone
        guest_emails[index] = email
        nights_booked[index] = nights
        amounts_paid[index] = advance
        booking_codes[index] = code
        room_statuses[index] = "Occupied"
        stay_logs[index].append(f"Checked in: {name} | Nights: {nights} | Advance: {money(advance)}")
        print(f"{name} checked in to room {room_numbers[index]}.")

        room_statuses[index] = "Occupied"
        stay_logs[index].append(f"Checked in: {room_numbers[index]} | Nights: {nights_booked[index]} | Advance paid: {amounts_paid[index]}")
        print("Checked in successfully!")


    def check_out(room_numbers, booking_codes, room_statuses, nights_booked,
                  service_charges, amounts_paid, stay_logs,
                  guest_names, guest_cnics, guest_phones, guest_emails):
        index = ask_room(room_numbers)
        if index is None:
            return
        if room_statuses[index] != "Occupied":
            print("Guest must be checked in to check out!")
            return
        ask_code(booking_codes, index, "Enter booking code: ")
        due = total_due(nights_booked[index], nightly_rates[index], service_charges[index])
        balance = due - amounts_paid[index]
        if balance > 0:
            print(f"Balance of {money(balance)} is still owed. Please settle the payment first (option 8).")
            return

        name = guest_names[index]
        stay_logs[index].append(f"Checked out: {name} | Total due: {money(due)} | Paid: {money(amounts_paid[index])} | Balance: {money(balance)}")
        guest_names[index] = ""
        guest_cnics[index] = ""
        guest_phones[index] = ""
        guest_emails[index] = ""
        nights_booked[index] = 0
        service_charges[index] = 0
        amounts_paid[index] = 0
        booking_codes[index] = ""
        room_statuses[index] = "Vacant"
        print(f"{name} checked out. Room {room_numbers[index]} is now vacant. Total bill: {money(due)}")


    def extend_stay(room_numbers, booking_codes, nights_booked,
                    stay_logs, room_statuses):
        index = ask_room(room_numbers)
        if index==-1:
            return
        
        if room_statuses[index] != "Occupied":
            print("Guest must be checked in to extend stay!")
            return
        ask_code(booking_codes, index, "Enter your booking code: ")
        extra_nights = ask_whole("Enter extra nights: ", 1, 30)
        nights_booked[index] += extra_nights
        print(f"Stay extended. Total nights now: {nights_booked[index]}")
        stay_logs[index].append(f"Stay extended. Total nights now: {nights_booked[index]}")


    def update_room_record(room_numbers, room_statuses, stay_logs,
                           nights_booked, service_charges, room_types,
                           guest_names, guest_cnics, guest_emails,
                           guest_phones, amounts_paid):
        index = ask_room(room_numbers)
        if index==-1:
            return
        if room_statuses[index] != "Occupied":
            print("Guest must be checked in to update data!")
            return
        print("\nWhat do you want to edit?")
        print("1. Name")
        print("2. CNIC")
        print("3. Phone Number")
        print("4. Email")
        print("5. Room Type")
        print("6. Amount paid")
        choice = input("Enter an option: ").strip()

        match choice:
            case "1":
                guest_names[index] = ask_name("New name: ")
            case "2":
                guest_cnics[index] = ask_cnic("New CNIC: ")
            case "3":
                guest_phones[index] = ask_phone("New Phone Number: ")
            case "4":
                guest_emails[index] = ask_email("New Email: ")
            case "5":
                new_type = ask_room_type("New room type (standard/deluxe/suite): ")
                rate=nightly_rates[index]
                if rate < min_rate(new_type):
                    print(f"Current rate {money(rate)} is below the {new_type} minimum. Enter a new rate.")
                    rate = ask_rate("New nightly rate: ", new_type)
                if room_statuses[index] == "Occupied" and total_due(nights_booked[index], rate, service_charges[index]) < amounts_paid[index]:
                    print("That rate would make the total due lower than the amount already paid!")
                    return
                old_type = room_types[index]
                room_types[index] = new_type
                nightly_rates[index] = rate
                stay_logs[index].append(f"Room type changed {old_type} -> {new_type} | Rate: {money(rate)}")
            case "6":
                rate = ask_rate("New nightly rate: ", room_types[index])
                if room_statuses[index] == "Occupied" and total_due(nights_booked[index], rate, service_charges[index]) < amounts_paid[index]:
                    print("That rate would make the total due lower than the amount already paid!")
                    return
                old_rate = nightly_rates[index]
                nightly_rates[index] = rate
                stay_logs[index].append(f"Rate changed {money(old_rate)} -> {money(rate)}")
            case _:
                print("Please enter a valid choice!")
                return

        stay_logs[index].append(f"Room {room_numbers[index]} updated (option {choice}).")
        print("Record updated successfully!")


    def search_room(room_numbers, guest_names, room_types, guest_cnics,
                    guest_phones, guest_emails, nights_booked, service_charges,
                    amounts_paid, booking_codes, room_statuses, stay_logs,
                    floor_numbers, nightly_rates):
        index = ask_room(room_numbers)
        if index ==-1:
            return
        show_room(room_numbers[index], guest_names[index], room_types[index],
                  guest_cnics[index], guest_phones[index], guest_emails[index],
                  nights_booked[index], service_charges[index], amounts_paid[index],
                  booking_codes[index], room_statuses[index], stay_logs[index],
                  floor_numbers[index], nightly_rates[index])


    def settle_payment(room_numbers, room_statuses, nights_booked,
                       service_charges, amounts_paid, stay_logs):
        index = ask_room(room_numbers)
        if index ==-1:
            return
        if room_statuses[index] != "Occupied":
            print("Guest must be checked in to settle payment!")
            return
        due = total_due(nights_booked[index], nightly_rates[index], service_charges[index])
        balance = due - amounts_paid[index]
        print(f"Total due: {money(due)} | Paid so far: {money(amounts_paid[index])} | Balance: {money(balance)}")
        if balance <= 0:
            print("Nothing is owed on this room.")
            return
        amount = ask_amount("Payment amount: ")
        if amounts_paid[index] + amount > due:
            print(f"Too much! The most you can pay now is {money(balance)}.")
            return
        amounts_paid[index] += amount
        stay_logs[index].append(f"Payment received: +{money(amount)} | Paid so far: {money(amounts_paid[index])}")
        print(f"Payment received. Remaining balance: {money(due - amounts_paid[index])}")


    def add_service_charge(room_numbers, room_statuses, room_types,
                           service_charges, stay_logs):
        index = ask_room(room_numbers)
        if index==-1:
            return
        if room_statuses[index] != "Occupied":
            print("Guest must be checked in to add a service charge!")
            return
        amount = ask_amount("Service charge amount: ")
        service_charges[index] += amount
        stay_logs[index].append(f"Room service: +{money(amount)} | Charges: {money(service_charges[index])}")
        print(f"Service charge added. Total charges: {money(service_charges[index])}")

    def view_stay_log(stay_logs, room_numbers):
        index = ask_room(room_numbers)
        if index ==-1:
            return
        print(f"\n--- Stay Logs for room number {room_numbers[index]} ---")
        for line in stay_logs[index]:
            print(line)
        due = total_due(nights_booked[index], nightly_rates[index], service_charges[index])
        print("\n--- Summary ---")
        print(f"Nightly rate: {money(nightly_rates[index])}")
        print(f"Nights: {nights_booked[index]}")
        print(f"Service charges: {money(service_charges[index])}")
        print(f"Total due: {money(due)}")
        print(f"Amount paid: {money(amounts_paid[index])}")
        print(f"Remaining balance: {money(due - amounts_paid[index])}")

    def list_all_rooms(room_numbers, guest_names, room_types,
                        guest_cnics, guest_phones, guest_emails,
                        nights_booked, service_charges, amounts_paid,
                        booking_codes, room_statuses, stay_logs,
                        floor_numbers, nightly_rates):
        if len(room_numbers) == 0:
            print("No rooms booked yet. Please book a room first!")
            return
        for index in range(len(room_numbers)):
            show_room(room_numbers[index], guest_names[index], room_types[index],
                              guest_cnics[index], guest_phones[index], guest_emails[index],
                              nights_booked[index], service_charges[index], amounts_paid[index],
                              booking_codes[index], room_statuses[index], stay_logs[index],
                              floor_numbers[index], nightly_rates[index])

            
    def apply_seasonal_discount(room_numbers, booking_codes, room_statuses, room_types,
                            nightly_rates, stay_logs):
        index = ask_room(room_numbers)
        if index ==-1:
            return
        ask_code(booking_codes, index, "Enter your booking code: ")
        if room_statuses[index] != "Occupied" or room_types[index]!="deluxe":
                    print("Discount can only be applied to occupied deluxe rooms")
                    return
        percent = ask_whole("Discount percentage (1-50): ", 1, 50)
        changed = 0
        for i in range(len(room_types)):
            if room_types[i] == "Deluxe" and room_statuses[i] == "Occupied":
                new_rate = round(nightly_rates[i] * (100 - percent) / 100, 2)
                nightly_rates[i] = new_rate
                stay_logs[i].append(f"Discount applied: -{percent}% | New rate: {money(new_rate)}")
                changed += 1
        if changed == 0:
            print("No occupied Deluxe rooms to discount.")
        else:
            print(f"Discount applied to {changed} room(s).")

        
    def reset_booking_code(booking_codes, room_numbers, room_statuses, stay_logs):
        index = ask_room(room_numbers)
        if index ==-1:
            return
        if room_statuses[index] != "Occupied":
            print("Guest must be checked in to add a service charge!")
            return
        ask_code(booking_codes, index, "Enter your previous booking code: ")
        new_code = ask_code("Enter new booking code: ")
        while new_code == booking_codes[index]:
            print("New code must be different from the current code!")
            new_code = ask_code("Enter new booking code: ")
        booking_codes[index]=new_code
        stay_logs[index].append(f"Booking code reset!")
        print(f"Booking code changed successfully!")

main()