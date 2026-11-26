from sqlalchemy.orm import Session

from app.models.image import UserImage


class ImageRepository:

    def create(self, db: Session, image: UserImage) -> UserImage:
        db.add(image)
        db.commit()
        db.refresh(image)

        return image

    def get_by_id(self, db: Session, image_id: int) -> UserImage | None:
        return (
            db.query(UserImage)
            .filter(UserImage.id == image_id)
            .first()
        )

    def get_by_user_id(
        self,
        db: Session,
        user_id: int
    ) -> list[UserImage]:
        return (
            db.query(UserImage)
            .filter(UserImage.user_id == user_id)
            .all()
        )

    def get_all(self, db: Session) -> list[UserImage]:
        return db.query(UserImage).all()

    def update(self, db: Session, image: UserImage) -> UserImage:
        db.commit()
        db.refresh(image)

        return image

    def delete(self, db: Session, image: UserImage) -> None:
        db.delete(image)
        db.commit()