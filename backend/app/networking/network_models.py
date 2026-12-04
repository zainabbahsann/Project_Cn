
from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    Boolean,
    ForeignKey,
    DateTime,
)
from sqlalchemy.sql import func

from backend.app.database import Base
from backend.app import models as existing_models


class ExamNetworkEvent(Base):
    __tablename__ = "exam_network_events"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    attempt_id = Column(
        Integer,
        ForeignKey("exam_attempts.id"),
        nullable=True,
        index=True,
    )

    event_type = Column(String(50), nullable=False, index=True)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(Text, nullable=True)
    details = Column(Text, nullable=True)

    timestamp = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )


class SuspiciousActivityFlag(Base):
    __tablename__ = "suspicious_activity_flags"

    id = Column(Integer, primary_key=True, index=True)

    student_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        index=True,
    )

    attempt_id = Column(
        Integer,
        ForeignKey("exam_attempts.id"),
        nullable=True,
        index=True,
    )

    event_id = Column(
        Integer,
        ForeignKey("exam_network_events.id"),
        nullable=True,
    )

    flag_type = Column(String(100), nullable=False)
    severity = Column(String(20), nullable=False, default="medium")
    description = Column(Text, nullable=True)

    is_resolved = Column(Boolean, nullable=False, default=False)

    created_at = Column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )
