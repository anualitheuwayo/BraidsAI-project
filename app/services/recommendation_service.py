from sqlalchemy.orm import Session

from app.models.recommendation import Recommendation
from app.repositories.braid_style_repository import BraidStyleRepository
from app.repositories.face_analysis_repository import FaceAnalysisRepository
from app.repositories.recommendation_repository import RecommendationRepository
from app.repositories.image_repository import ImageRepository


class RecommendationService:

    MAX_RECOMMENDATIONS = 3

    def __init__(self):
        self.recommendation_repository = RecommendationRepository()
        self.braid_style_repository = BraidStyleRepository()
        self.face_analysis_repository = FaceAnalysisRepository()
        self.image_repository = ImageRepository()

    def generate_recommendations(
        self,
        db: Session,
        user_id: int,
        image_id: int
    ) -> list[Recommendation]:

        image = self.image_repository.get_by_id(
            db,
            image_id
        )

        if not image:
            raise ValueError("Image not found")

        if image.user_id != user_id:
            raise ValueError(
                "Image does not belong to this user"
            )

        face_analysis = (
            self.face_analysis_repository.get_by_image_id(
                db,
                image_id
            )
        )

        if not face_analysis:
            raise ValueError(
                "Face analysis has not been completed"
            )

        existing_recommendations = (
            self.recommendation_repository.get_by_image_id(
                db,
                image_id
            )
        )

        if existing_recommendations:
            return existing_recommendations[
                :self.MAX_RECOMMENDATIONS
            ]

        braid_styles = self.braid_style_repository.get_all(
            db
        )

        if not braid_styles:
            raise ValueError(
                "No braid styles are available"
            )

        matching_styles = []

        for style in braid_styles:

            if not style.face_shape_tags:
                continue

            tags = [
                tag.strip().lower()
                for tag in style.face_shape_tags.split(",")
            ]

            if face_analysis.face_shape.lower() in tags:
                matching_styles.append(style)

        if not matching_styles:
            matching_styles = braid_styles

        recommendations = []

        for rank, style in enumerate(
            matching_styles[:self.MAX_RECOMMENDATIONS],
            start=1
        ):

            score = 1.0 - ((rank - 1) * 0.1)

            recommendation = Recommendation(
                user_id=user_id,
                image_id=image_id,
                face_analysis_id=face_analysis.id,
                braid_style_id=style.id,
                rank=rank,
                score=score,
                reason=(
                    f"Recommended for "
                    f"{face_analysis.face_shape} "
                    f"face shape."
                )
            )

            saved_recommendation = (
                self.recommendation_repository.create(
                    db,
                    recommendation
                )
            )

            recommendations.append(
                saved_recommendation
            )

        return recommendations