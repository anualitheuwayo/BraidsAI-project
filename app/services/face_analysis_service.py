from sqlalchemy.orm import Session

from app.models.face_analysis import FaceAnalysis
from app.repositories.face_analysis_repository import (
    FaceAnalysisRepository
)
from app.repositories.image_repository import ImageRepository


class FaceAnalysisService:

    def __init__(self):
        self.face_analysis_repository = FaceAnalysisRepository()
        self.image_repository = ImageRepository()

    def analyze_image(
        self,
        db: Session,
        image_id: int
    ) -> FaceAnalysis:

        image = self.image_repository.get_by_id(
            db,
            image_id
        )

        if not image:
            raise ValueError("Image not found")

        existing_analysis = (
            self.face_analysis_repository.get_by_image_id(
                db,
                image_id
            )
        )

        if existing_analysis:
            return existing_analysis

        face_shape = "oval"
        confidence = 0.85
        model_version = "mock-v1"

        analysis = FaceAnalysis(
            image_id=image_id,
            face_shape=face_shape,
            confidence=confidence,
            model_version=model_version
        )

        return self.face_analysis_repository.create(
            db,
            analysis
        )