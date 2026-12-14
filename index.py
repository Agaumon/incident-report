import os, time

# Clear function
def clear(secs):
    time.sleep(secs)
    os.system('clear')

clear(1)

# Create incident function
def create_report():
    # User input
    while True:
        try:
            number_of_incidents = int(input("Number of incidents: "))

            if number_of_incidents < 0:
                print("Invalid input. Number of incidents cannot be less than 0.")
                clear(1)
                continue

            break

        except ValueError:
            print("Invalid input. Please enter a whole number.")
            clear(1)

    # Create empty list
    incidents = []

    clear(.5)

    # Loop through number of incidents to create an incident report for each
    for number in range(number_of_incidents):
        print(f'===== INCIDENT REPORT {number + 1} =====')
        print()

        # Inputs
        incident_type = input("Type: ")
        location = input("Location: ")
        severity = input("Severity: ")
        description = input("Description: ")

        # Create dictionary using inputs
        incident_report = {
            "incident": incident_type,
            "location": location,
            "severity": severity,
            "description": description
        }
        # Append dictionaries to incidents
        incidents.append(incident_report)
        clear(.5)
    return incidents

def display_report(list):
    # Number list indexes starting from 1
    for number, i in enumerate(list, start = 1):
        # Print dictionary details for each dictionary in incidents list
        print(f'INCIDENT REPORT #{number}')
        print(f'Type: {i["incident"]}')
        print(f'Location: {i["location"]}')
        print(f'Severity: {i["severity"]}')
        print(f'Description: {i["description"]}')
        print()

def search_report(incidents):
    # Create empty list
    filter_list = []

    while True:
        clear(.5)
        # User input
        ask_search = input('Would you like to search for specific incident(s)? ').lower()

        if ask_search == 'yes':

            clear(.5)

            while True:
                # Search filter query
                search_filter = input("Search filter: ").lower()

                # Search conditionals
                if search_filter == "incident type":
                    key = "incident"
                    break
                elif search_filter == "location":
                    key = "location"
                    break
                elif search_filter == "severity":
                    key = "severity"
                    break
                else:
                    print("Invalid search filter.")


            clear(.5)

            # Search parameter input
            search_parameter = input(f'Enter {search_filter}: ').lower()

            clear(.5)
            
            # Loop through incidents using parameter and append to filter list
            for i in incidents:
                if search_parameter == i[key].lower():
                    filter_list.append(i)
                else:
                    print("Invalid input. Try again.")
            break

        elif ask_search == 'no':
            return filter_list
        else:
            clear(1)
            print('Invalid input. Please try again.')
    return filter_list

def add_incident(incidents):
    while True:
        incident_add = input("Would you like to add any additional incidents? ").lower()
        clear(.5)

        # Loop conditionally
        while incident_add == "yes":
            # Create new report
            print(f'===== ADDITIONAL INCIDENT REPORT =====')
            incident_type = input("Type: ")
            location = input("Location: ")
            severity = input("Severity: ")
            description = input("Description: ")

            # Create dictionary using inputs
            incident_report = {
                "incident": incident_type,
                "location": location,
                "severity": severity,
                "description": description
            }

            clear(.5)

            incident_add = input("Would you like to add any additional incidents? ").lower()
            
            incidents.append(incident_report)
        if incident_add == 'no':
            break
        else:
            print('Invalid input. Please try again.')
            clear(.5)
            continue
    return incidents

def delete_incident(incidents):
    while True:
        # Display incident choices
        display_report(incidents)
        try:
            incident_choice = int(input('Which incident report would you like to remove? '))
            clear(1)

            if incident_choice <= 0 or incident_choice > len(incidents):
                print("Incorrect input. Please enter a whole number in range of the number of existing incidents.")
                clear(1)
                continue
            
            break

        except (ValueError,TypeError):
            print("Incorrect input. Please enter a whole number.")
            clear(1)

    clear(.5)

    # Number incidents and remove incident by number
    for number, incident in enumerate(incidents, start = 1):
        while True:
            if incident_choice == number:
                incidents.remove(incident)
                return incidents
            else:
                print('Incorrect input. Please try again.')
                continue


    incidents.remove(incident_choice)
    return incidents

def incident_menu(incidents):
    while True:
        clear(1)
        print('1. View incident reports')
        print('2. Add incident report')
        print('3. Search incidents')
        print('4. Delete incident(s)')
        print('5. Exit')

        choice = input('Choose an option: ')

        clear(.5)

        if choice == '1':
            display_report(incidents)
            clear(3)
        elif choice == '2':
            incidents = add_incident(incidents)
            clear(.5)
            display_report(incidents)
        elif choice == '3':
            filtered_list = search_report(incidents)
            display_report(filtered_list)
            clear(1.5)
        elif choice == '4':
            display_report(incidents)
            delete_incident(incidents)
            clear(1)
            display_report(incidents)
        elif choice == '5':
            break
        else:
            print('Invalid choice. Try again.')

incidents = create_report()
incident_menu(incidents)