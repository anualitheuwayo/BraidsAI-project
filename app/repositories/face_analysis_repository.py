from sqlalchemy.orm import Session

from app.models.face_analysis import FaceAnalysis


class FaceAnalysisRepository:

    def create(
        self,
        db: Session,
        analysis: FaceAnalysis
    ) -> FaceAnalysis:
        db.add(analysis)
        db.commit()
        db.refresh(analysis)

        return analysis

    def get_by_id(
        self,
        db: Session,
        analysis_id: int
    ) -> FaceAnalysis | None:
        return (
            db.query(FaceAnalysis)
            .filter(FaceAnalysis.id == analysis_id)
            .first()
        )

    def get_by_image_id(
        self,
        db: Session,
        image_id: int
    ) -> FaceAnalysis | None:
        return (
            db.query(FaceAnalysis)
            .filter(FaceAnalysis.image_id == image_id)
            .first()
        )

    def get_all(
        self,
        db: Session
    ) -> list[FaceAnalysis]:
        return db.query(FaceAnalysis).all()

    def update(
        self,
        db: Session,
        analysis: FaceAnalysis
    ) -> FaceAnalysis:
        db.commit()
        db.refresh(analysis)

        return analysis

    def delete(
        self,
        db: Session,
        analysis: FaceAnalysis
    ) -> None:
        db.delete(analysis)
        db.commit()