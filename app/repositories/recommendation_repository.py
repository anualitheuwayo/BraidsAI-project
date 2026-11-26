from sqlalchemy.orm import Session

from app.models.recommendation import Recommendation


class RecommendationRepository:

    def create(
        self,
        db: Session,
        recommendation: Recommendation
    ) -> Recommendation:
        db.add(recommendation)
        db.commit()
        db.refresh(recommendation)

        return recommendation

    def get_by_id(
        self,
        db: Session,
        recommendation_id: int
    ) -> Recommendation | None:
        return (
            db.query(Recommendation)
            .filter(Recommendation.id == recommendation_id)
            .first()
        )

    def get_by_user_id(
        self,
        db: Session,
        user_id: int
    ) -> list[Recommendation]:
        return (
            db.query(Recommendation)
            .filter(Recommendation.user_id == user_id)
            .all()
        )

    def get_by_image_id(
        self,
        db: Session,
        image_id: int
    ) -> list[Recommendation]:
        return (
            db.query(Recommendation)
            .filter(Recommendation.image_id == image_id)
            .order_by(Recommendation.rank.asc())
            .all()
        )

    def get_all(
        self,
        db: Session
    ) -> list[Recommendation]:
        return db.query(Recommendation).all()

    def update(
        self,
        db: Session,
        recommendation: Recommendation
    ) -> Recommendation:
        db.commit()
        db.refresh(recommendation)

        return recommendation

    def delete(
        self,
        db: Session,
        recommendation: Recommendation
    ) -> None:
        db.delete(recommendation)
        db.commit()