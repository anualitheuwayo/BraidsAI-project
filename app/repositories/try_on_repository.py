from sqlalchemy.orm import Session

from app.models.try_on_result import TryOnResult


class TryOnRepository:

    def create(
        self,
        db: Session,
        try_on_result: TryOnResult
    ) -> TryOnResult:
        db.add(try_on_result)
        db.commit()
        db.refresh(try_on_result)

        return try_on_result

    def get_by_id(
        self,
        db: Session,
        try_on_id: int
    ) -> TryOnResult | None:
        return (
            db.query(TryOnResult)
            .filter(TryOnResult.id == try_on_id)
            .first()
        )

    def get_by_recommendation_id(
        self,
        db: Session,
        recommendation_id: int
    ) -> TryOnResult | None:
        return (
            db.query(TryOnResult)
            .filter(TryOnResult.recommendation_id == recommendation_id)
            .first()
        )

    def get_all(
        self,
        db: Session
    ) -> list[TryOnResult]:
        return db.query(TryOnResult).all()

    def update(
        self,
        db: Session,
        try_on_result: TryOnResult
    ) -> TryOnResult:
        db.commit()
        db.refresh(try_on_result)

        return try_on_result

    def delete(
        self,
        db: Session,
        try_on_result: TryOnResult
    ) -> None:
        db.delete(try_on_result)
        db.commit()
