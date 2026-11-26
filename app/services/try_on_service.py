from datetime import datetime

from sqlalchemy.orm import Session

from app.models.try_on_result import TryOnResult
from app.repositories.braid_style_repository import BraidStyleRepository
from app.repositories.image_repository import ImageRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.try_on_repository import TryOnRepository


class TryOnService:

    def __init__(self):
        self.try_on_repository = TryOnRepository()
        self.recommendation_repository = RecommendationRepository()
        self.image_repository = ImageRepository()
        self.braid_style_repository = BraidStyleRepository()

    def create_try_on(
        self,
        db: Session,
        user_id: int,
        recommendation_id: int
    ) -> TryOnResult:

        recommendation = (
            self.recommendation_repository.get_by_id(
                db,
                recommendation_id
            )
        )

        if not recommendation:
            raise ValueError(
                "Recommendation not found"
            )

        if recommendation.user_id != user_id:
            raise ValueError(
                "Recommendation does not belong to this user"
            )

        image = self.image_repository.get_by_id(
            db,
            recommendation.image_id
        )

        if not image:
            raise ValueError(
                "Original image not found"
            )

        braid_style = self.braid_style_repository.get_by_id(
            db,
            recommendation.braid_style_id
        )

        if not braid_style:
            raise ValueError(
                "Braid style not found"
            )

        existing_result = (
            self.try_on_repository.get_by_recommendation_id(
                db,
                recommendation_id
            )
        )

        if existing_result:
            return existing_result

        try_on_result = TryOnResult(
            recommendation_id=recommendation.id,
            original_image_id=image.id,
            braid_style_id=braid_style.id,
            result_image_url=None,
            status="pending"
        )

        return self.try_on_repository.create(
            db,
            try_on_result
        )

    def complete_try_on(
        self,
        db: Session,
        try_on_id: int,
        result_image_url: str
    ) -> TryOnResult:

        try_on_result = self.try_on_repository.get_by_id(
            db,
            try_on_id
        )

        if not try_on_result:
            raise ValueError(
                "Try-on result not found"
            )

        try_on_result.result_image_url = result_image_url
        try_on_result.status = "completed"
        try_on_result.completed_at = datetime.utcnow()
        try_on_result.error_message = None

        return self.try_on_repository.update(
            db,
            try_on_result
        )

    def fail_try_on(
        self,
        db: Session,
        try_on_id: int,
        error_message: str
    ) -> TryOnResult:

        try_on_result = self.try_on_repository.get_by_id(
            db,
            try_on_id
        )

        if not try_on_result:
            raise ValueError(
                "Try-on result not found"
            )

        try_on_result.status = "failed"
        try_on_result.error_message = error_message

        return self.try_on_repository.update(
            db,
            try_on_result
        )

    def get_try_on(
        self,
        db: Session,
        try_on_id: int
    ) -> TryOnResult | None:

        return self.try_on_repository.get_by_id(
            db,
            try_on_id
        )