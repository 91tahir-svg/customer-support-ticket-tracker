import datetime

class TicketTracker:
    def __init__(self):
        self.tickets = []

    def create_ticket(self, title, description, priority="Medium"):
        ticket = {
            "id": len(self.tickets) + 1,
            "title": title,
            "description": description,
            "priority": priority,
            "status": "Open",
            "created_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.tickets.append(ticket)
        return ticket

    def list_tickets(self):
        return self.tickets

    def update_status(self, ticket_id, new_status):
        for ticket in self.tickets:
            if ticket["id"] == ticket_id:
                ticket["status"] = new_status
                return True
        return False

if __name__ == "__main__":
    tracker = TicketTracker()
    t1 = tracker.create_ticket("Login Issue", "User unable to reset password", "High")
    print(f"Created Ticket #{t1['id']}: {t1['title']}")
