from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from .database import Base


class Ticket(Base):
    __tablename__ = "tickets"

    # Primary key
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # Custom ticket ID
    ticket_id = Column(
        String,
        unique=True,
        nullable=False
    )

    # Customer info
    customer_name = Column(
        String,
        nullable=False
    )

    customer_email = Column(
        String,
        nullable=False
    )

    # Ticket details
    subject = Column(
        String,
        nullable=False
    )

    description = Column(
        Text,
        nullable=False
    )

    # Status
    status = Column(
        String,
        default="Open"
    )

    # Created timestamp
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    # Updated timestamp
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )