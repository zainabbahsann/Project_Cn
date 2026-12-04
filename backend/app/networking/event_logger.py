
from backend.app.database import SessionLocal
from backend.app.networking.network_models import ExamNetworkEvent


def log_network_event(
    student_id: int,
    event_type: str,
    attempt_id: int = None,
    ip_address: str = None,
    user_agent: str = None,
    details: str = None,
):
    """
    Save a network event and check for suspicious activity.
    """

    db = SessionLocal()

    try:
        event = ExamNetworkEvent(
            student_id=student_id,
            attempt_id=attempt_id,
            event_type=event_type,
            ip_address=ip_address,
            user_agent=user_agent,
            details=details,
        )

        db.add(event)
        db.commit()
        db.refresh(event)

        # Automatically check for suspicious activity
        if attempt_id is not None:
            try:
                from backend.app.networking.suspicious_logger import (
                    check_multiple_ips,
                    check_identity_changes,
                )

                check_multiple_ips(attempt_id)
                check_identity_changes(attempt_id)

            except Exception as error:
                print(f"Suspicious activity check failed: {error}")

        return event

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
