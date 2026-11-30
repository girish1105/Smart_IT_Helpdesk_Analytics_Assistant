# ==========================================
# Smart IT Helpdesk Analytics & Assistant
# ==========================================
# Author: Makam Girish
# Description:
# AI Helpdesk Assistant using JSON Data
# ==========================================

import json

# Load ticket data
try:
    with open("helpdesk_tickets.json", "r") as file:
        tickets = json.load(file)
except FileNotFoundError:
    print("Error: helpdesk_tickets.json file not found.")
    exit()


def find_ticket(ticket_id):
    """Find ticket by ID."""
    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket
    return None


def get_recommendation(ticket):
    """Generate AI-style recommendation."""

    if ticket["status"] == "Open":

        if ticket["priority"] == "Critical":
            return (
                "URGENT: Escalate immediately to Level-2 support. "
                "Business impact is potentially high."
            )

        elif ticket["priority"] == "High":
            return (
                "High Priority: Assign technician immediately "
                "and monitor SLA closely."
            )

        elif ticket["priority"] == "Medium":
            return (
                "Schedule resolution during the current support cycle."
            )

        else:
            return (
                "Low Priority: Queue for standard support processing."
            )

    else:

        if ticket["resolution_hours"] > ticket["sla_hours"]:
            return (
                "Ticket closed after SLA breach. "
                "Perform root cause analysis."
            )

        return (
            "Ticket resolved successfully within SLA."
        )


def display_ticket(ticket):
    """Display ticket information."""

    print("\n" + "=" * 50)
    print("TICKET DETAILS")
    print("=" * 50)

    print(f"Ticket ID         : {ticket['ticket_id']}")
    print(f"Employee          : {ticket['employee']}")
    print(f"Department        : {ticket['department']}")
    print(f"Category          : {ticket['category']}")
    print(f"Priority          : {ticket['priority']}")
    print(f"Status            : {ticket['status']}")
    print(f"Resolution Hours  : {ticket['resolution_hours']}")
    print(f"SLA Hours         : {ticket['sla_hours']}")

    print("\nRECOMMENDATION")
    print("-" * 50)
    print(get_recommendation(ticket))


def show_summary():
    """Display analytics summary."""

    total_tickets = len(tickets)

    open_tickets = len(
        [t for t in tickets if t["status"] == "Open"]
    )

    closed_tickets = len(
        [t for t in tickets if t["status"] == "Closed"]
    )

    sla_breaches = len(
        [
            t for t in tickets
            if t["status"] == "Closed"
            and t["resolution_hours"] is not None
            and t["resolution_hours"] > t["sla_hours"]
        ]
    )

    resolution_values = [
        t["resolution_hours"]
        for t in tickets
        if t["status"] == "Closed"
        and t["resolution_hours"] is not None
    ]

    avg_resolution = sum(resolution_values) / len(resolution_values)

    print("\n" + "=" * 50)
    print("HELPDESK ANALYTICS SUMMARY")
    print("=" * 50)

    print(f"Total Tickets      : {total_tickets}")
    print(f"Open Tickets       : {open_tickets}")
    print(f"Closed Tickets     : {closed_tickets}")
    print(f"SLA Breaches       : {sla_breaches}")
    print(f"Average Resolution : {avg_resolution:.2f} Hours")


# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n")
    print("=" * 50)
    print("SMART IT HELPDESK ASSISTANT")
    print("=" * 50)

    print("1. Search Ticket")
    print("2. View Summary")
    print("3. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        try:
            ticket_id = int(
                input("Enter Ticket ID: ")
            )

            ticket = find_ticket(ticket_id)

            if ticket:
                display_ticket(ticket)
            else:
                print("Ticket not found.")

        except ValueError:
            print("Please enter a valid numeric Ticket ID.")

    elif choice == "2":
        show_summary()

    elif choice == "3":
        print("Exiting Helpdesk Assistant...")
        break

    else:
        print("Invalid choice. Please try again.")