import json

# ==========================================
# Smart IT Helpdesk Analytics & Assistant
# ==========================================

tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]

# =====================================================
# Task 1 - Print all Ticket IDs
# =====================================================

print("TASK 1 - Ticket IDs")
for ticket in tickets:
    print(ticket["ticket_id"])

# =====================================================
# Task 2 - Total Tickets
# =====================================================

total_tickets = len(tickets)
print("\nTASK 2 - Total Tickets:", total_tickets)

# =====================================================
# Task 3 - Open and Closed Tickets
# =====================================================

open_count = 0
closed_count = 0

for ticket in tickets:
    if ticket["status"] == "Open":
        open_count += 1
    elif ticket["status"] == "Closed":
        closed_count += 1

print("\nTASK 3")
print("Open Tickets:", open_count)
print("Closed Tickets:", closed_count)

# =====================================================
# Task 4 - Count by Priority
# =====================================================

priority_counts = {
    "Low": 0,
    "Medium": 0,
    "High": 0,
    "Critical": 0
}

for ticket in tickets:
    priority_counts[ticket["priority"]] += 1

print("\nTASK 4 - Priority Counts")
print(priority_counts)

# =====================================================
# Task 5 - Count by Department
# =====================================================

department_counts = {}

for ticket in tickets:
    dept = ticket["department"]
    department_counts[dept] = department_counts.get(dept, 0) + 1

print("\nTASK 5 - Department Counts")
print(department_counts)

# =====================================================
# Task 6 - Count by Category
# =====================================================

category_counts = {}

for ticket in tickets:
    category = ticket["category"]
    category_counts[category] = category_counts.get(category, 0) + 1

print("\nTASK 6 - Category Counts")
print(category_counts)

# =====================================================
# Task 7 - Average Resolution Time
# =====================================================

resolution_times = []

for ticket in tickets:
    if ticket["status"] == "Closed":
        resolution_times.append(ticket["resolution_hours"])

average_resolution = sum(resolution_times) / len(resolution_times)

print("\nTASK 7")
print("Average Resolution Time:", round(average_resolution, 2))

# =====================================================
# Task 8 - SLA Breaches
# =====================================================

sla_breach_ids = []

for ticket in tickets:

    if (
        ticket["status"] == "Closed"
        and ticket["resolution_hours"] > ticket["sla_hours"]
    ):
        sla_breach_ids.append(ticket["ticket_id"])

print("\nTASK 8")
print("SLA Breached Tickets:", sla_breach_ids)

# =====================================================
# Task 9 - Critical Tickets
# =====================================================

print("\nTASK 9")

for ticket in tickets:
    if ticket["priority"] == "Critical":
        print(ticket["employee"], "-", ticket["ticket_id"])

# =====================================================
# Task 10 - count_by_status()
# =====================================================

def count_by_status(tickets, status):
    count = 0

    for ticket in tickets:
        if ticket["status"] == status:
            count += 1

    return count

print("\nTASK 10")
print("Open:", count_by_status(tickets, "Open"))
print("Closed:", count_by_status(tickets, "Closed"))

# =====================================================
# Task 11 - get_sla_breaches()
# =====================================================

def get_sla_breaches(tickets):

    breached = []

    for ticket in tickets:
        if (
            ticket["status"] == "Closed"
            and ticket["resolution_hours"] > ticket["sla_hours"]
        ):
            breached.append(ticket["ticket_id"])

    return breached

print("\nTASK 11")
print(get_sla_breaches(tickets))

# =====================================================
# Task 12 - department_summary()
# =====================================================

def department_summary(tickets):

    summary = {}

    for ticket in tickets:
        dept = ticket["department"]
        summary[dept] = summary.get(dept, 0) + 1

    return summary

print("\nTASK 12")
print(department_summary(tickets))

# =====================================================
# Task 13 - Invalid Status Handling
# =====================================================

print("\nTASK 13")

user_status = "Pending"

valid_status = ["Open", "Closed"]

if user_status not in valid_status:
    print("Invalid status:", user_status)
else:
    print(count_by_status(tickets, user_status))

# =====================================================
# Task 14 - Report Dictionary
# =====================================================

report = {
    "total": total_tickets,
    "open": open_count,
    "closed": closed_count,
    "sla_breaches": len(sla_breach_ids),
    "average_resolution_hours": round(average_resolution, 2)
}

print("\nTASK 14")
print(report)

# =====================================================
# Task 15 - JSON Report
# =====================================================

report_json = json.dumps(report, indent=4)

print("\nTASK 15")
print(report_json)