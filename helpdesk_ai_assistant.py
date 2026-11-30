# ==========================================
# Smart IT Helpdesk Analytics & Assistant
# ==========================================
# Author: Makam Girish
# Description:
# AI Helpdesk Assistant using JSON Data
# ==========================================

import json

# ==========================================
# LOAD JSON DATA
# ==========================================

try:
    with open("helpdesk_tickets.json", "r") as file:
        tickets = json.load(file)

except FileNotFoundError:
    print("Error: helpdesk_tickets.json file not found.")
    exit()

# ==========================================
# FAQ KNOWLEDGE BASE
# ==========================================

faq = {
    "password reset":
        "Use the company password reset portal. Never share your password with anyone.",

    "wifi":
        "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter. Contact IT if the issue continues.",

    "internet":
        "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter. Contact IT if the issue continues.",

    "software access":
        "Raise an access request through the approved company service desk and include the business reason.",

    "laptop overheating":
        "Save your work, close unnecessary applications, keep ventilation areas clear and contact IT support if overheating continues.",

    "locked account":
        "Use the approved account unlock process or contact the IT service desk. Do not share passwords or one-time codes."
}

# ==========================================
# TICKET SEARCH
# ==========================================

def find_ticket(ticket_id):

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return None

# ==========================================
# AI RECOMMENDATION ENGINE
# ==========================================

def get_recommendation(ticket):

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

        if (
            ticket["resolution_hours"] is not None
            and ticket["resolution_hours"] > ticket["sla_hours"]
        ):
            return (
                "Ticket closed after SLA breach. "
                "Perform root cause analysis."
            )

        return "Ticket resolved successfully within SLA."

# ==========================================
# DISPLAY TICKET
# ==========================================

def display_ticket(ticket):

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

# ==========================================
# ANALYTICS SUMMARY
# ==========================================

def show_summary():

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

    report = {
        "total_tickets": total_tickets,
        "open_tickets": open_tickets,
        "closed_tickets": closed_tickets,
        "sla_breaches": sla_breaches,
        "average_resolution_hours": round(avg_resolution, 2)
    }

    print("\n" + "=" * 50)
    print("HELPDESK ANALYTICS SUMMARY")
    print("=" * 50)

    print(f"Total Tickets      : {total_tickets}")
    print(f"Open Tickets       : {open_tickets}")
    print(f"Closed Tickets     : {closed_tickets}")
    print(f"SLA Breaches       : {sla_breaches}")
    print(f"Average Resolution : {avg_resolution:.2f} Hours")

    print("\nJSON REPORT")
    print("-" * 50)
    print(json.dumps(report, indent=4))

# ==========================================
# FAQ ASSISTANT
# ==========================================

def faq_assistant():

    question = input("\nAsk your IT question: ").lower()

    for keyword, answer in faq.items():

        if keyword in question:

            print("\nAPPROVED GUIDANCE")
            print("-" * 50)
            print(answer)

            print(
                "\nWhy Retrieval Is Safer:"
                "\nApproved answers are retrieved from a verified knowledge base."
                "\nThis avoids generating incorrect or unapproved guidance."
            )

            return

    print(
        "\nI could not find a verified answer. "
        "Please contact the IT service desk."
    )

# ==========================================
# RULE-BASED AGENT
# ==========================================

def agent_workflow():

    question = input("\nDescribe your IT issue: ").lower()

    category = "Unknown"

    if any(word in question for word in ["wifi", "internet", "network"]):
        category = "Network"

    elif any(word in question for word in ["password", "locked", "access"]):
        category = "Access"

    elif any(word in question for word in ["laptop", "hardware", "keyboard"]):
        category = "Hardware"

    elif any(word in question for word in ["software", "application", "app"]):
        category = "Software"

    guidance = None

    for keyword, answer in faq.items():
        if keyword in question:
            guidance = answer
            break

    if guidance:
        status = "Match Found"
        action = guidance
    else:
        status = "Escalate"
        action = "Please contact the IT service desk."

    result = {
        "category": category,
        "action": action,
        "status": status
    }

    print("\nAGENT RESPONSE")
    print("-" * 50)
    print(json.dumps(result, indent=4))

    print("\nAgent Explanation:")
    print("1. Classified issue using keywords.")
    print("2. Searched FAQ knowledge base.")
    print("3. Returned approved guidance.")
    print("4. Escalated if no answer was found.")

# ==========================================
# JSON REQUEST EXERCISE (D1)
# ==========================================

def json_demo():

    ticket_json = """
    {
        "employee_id": 101,
        "department": "HR",
        "question": "My laptop is connected to Wi-Fi but internet is not working"
    }
    """

    data = json.loads(ticket_json)

    print("\nJSON REQUEST")
    print("-" * 50)

    print("Employee ID:", data["employee_id"])
    print("Department :", data["department"])
    print("Question   :", data["question"])

    response = {
        "employee_id": data["employee_id"],
        "detected_category": "Network",
        "suggested_action":
            "Reconnect Wi-Fi, restart adapter and contact IT if issue continues."
    }

    print("\nJSON RESPONSE")
    print("-" * 50)
    print(json.dumps(response, indent=4))

# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n")
    print("=" * 60)
    print("SMART IT HELPDESK AI ASSISTANT")
    print("=" * 60)

    print("1. Search Ticket")
    print("2. View Analytics Summary")
    print("3. FAQ Assistant")
    print("4. Rule-Based Agent")
    print("5. JSON Exercise Demo")
    print("6. Exit")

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
        faq_assistant()

    elif choice == "4":
        agent_workflow()

    elif choice == "5":
        json_demo()

    elif choice == "6":
        print("Exiting Helpdesk Assistant...")
        break

    else:
        print("Invalid choice. Please try again.")