
from backend.app.database import SessionLocal
from backend.app.networking.network_models import SuspiciousActivityFlag


def flag_suspicious_activity(
    student_id: int,
    flag_type: str,
    attempt_id: int = None,
    event_id: int = None,
    severity: str = "medium",
    description: str = None,
):
    """
    Save a suspicious activity flag to the database.
    """

    db = SessionLocal()

    try:
        flag = SuspiciousActivityFlag(
            student_id=student_id,
            attempt_id=attempt_id,
            event_id=event_id,
            flag_type=flag_type,
            severity=severity,
            description=description,
        )

        db.add(flag)
        db.commit()
        db.refresh(flag)

        return flag

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
def check_multiple_ips(attempt_id: int):
    from backend.app.networking.network_models import ExamNetworkEvent

    db = SessionLocal()

    try:
        events = (
            db.query(ExamNetworkEvent)
            .filter(
                ExamNetworkEvent.attempt_id == attempt_id,
                ExamNetworkEvent.ip_address.isnot(None),
            )
            .all()
        )

        unique_ips = {
            event.ip_address for event in events
        }

        if len(unique_ips) > 1:
            existing_flag = (
                db.query(SuspiciousActivityFlag)
                .filter(
                    SuspiciousActivityFlag.attempt_id == attempt_id,
                    SuspiciousActivityFlag.flag_type == "multiple_ip_addresses",
                    SuspiciousActivityFlag.is_resolved == False,
                )
                .first()
            )

            if not existing_flag:
                flag = SuspiciousActivityFlag(
                    student_id=events[0].student_id,
                    attempt_id=attempt_id,
                    flag_type="multiple_ip_addresses",
                    severity="high",
                    description=(
                        "The same exam attempt recorded activity "
                        "from multiple IP addresses: "
                        + ", ".join(sorted(unique_ips))
                    ),
                )

                db.add(flag)
                db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
def check_identity_changes(attempt_id: int):
    from backend.app.networking.network_models import ExamNetworkEvent

    db = SessionLocal()

    try:
        events = (
            db.query(ExamNetworkEvent)
            .filter(
                ExamNetworkEvent.attempt_id == attempt_id
            )
            .order_by(ExamNetworkEvent.timestamp.asc())
            .all()
        )

        if len(events) < 2:
            return

        start_event = events[0]

        for event in events[1:]:
            if (
                start_event.ip_address
                and event.ip_address
                and event.ip_address != start_event.ip_address
            ):
                existing = (
                    db.query(SuspiciousActivityFlag)
                    .filter(
                        SuspiciousActivityFlag.attempt_id == attempt_id,
                        SuspiciousActivityFlag.flag_type == "IP_CHANGED",
                        SuspiciousActivityFlag.is_resolved == False,
                    )
                    .first()
                )

                if not existing:
                    db.add(SuspiciousActivityFlag(
                        student_id=event.student_id,
                        attempt_id=attempt_id,
                        event_id=event.id,
                        flag_type="IP_CHANGED",
                        severity="high",
                        description=(
                            f"IP changed from {start_event.ip_address} "
                            f"to {event.ip_address}"
                        ),
                    ))

            if (
                start_event.user_agent
                and event.user_agent
                and event.user_agent != start_event.user_agent
            ):
                existing = (
                    db.query(SuspiciousActivityFlag)
                    .filter(
                        SuspiciousActivityFlag.attempt_id == attempt_id,
                        SuspiciousActivityFlag.flag_type == "UA_CHANGED",
                        SuspiciousActivityFlag.is_resolved == False,
                    )
                    .first()
                )

                if not existing:
                    db.add(SuspiciousActivityFlag(
                        student_id=event.student_id,
                        attempt_id=attempt_id,
                        event_id=event.id,
                        flag_type="UA_CHANGED",
                        severity="medium",
                        description="Browser/User-Agent changed during exam",
                    ))

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
