from sqlalchemy.orm import Session

from database import get_db


def get_database(db: Session = None):
    return get_db()