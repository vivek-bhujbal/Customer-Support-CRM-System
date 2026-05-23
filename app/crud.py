from sqlalchemy import or_
from .models import Ticket


def create_ticket(db, data):
    count = db.query(Ticket).count()

    ticket = Ticket(
        ticket_id=f"TKT-{count+1:03}",
        customer_name=data.customer_name,
        customer_email=data.customer_email,
        subject=data.subject,
        description=data.description,
        status="Open"
    )

    db.add(ticket)
    db.commit()
    db.refresh(ticket)

    return ticket


def get_tickets(db, status=None, search=None):
    query = db.query(Ticket)

    if status:
        query = query.filter(
            Ticket.status == status
        )

    if search:
        query = query.filter(
            or_(
                Ticket.customer_name.contains(search),
                Ticket.customer_email.contains(search),
                Ticket.ticket_id.contains(search)
            )
        )

    return query.all()


def get_ticket(db, ticket_id):
    return db.query(Ticket).filter(
        Ticket.ticket_id == ticket_id
    ).first()


def update_ticket(db, ticket_id, data):
    ticket = get_ticket(db, ticket_id)

    ticket.status = data.status

    db.commit()
    db.refresh(ticket)

    return ticket