from sqlalchemy.orm import Session

from app.models.braid_style import BraidStyle


class BraidStyleRepository:

    def create(
        self,
        db: Session,
        braid_style: BraidStyle
    ) -> BraidStyle:
        db.add(braid_style)
        db.commit()
        db.refresh(braid_style)

        return braid_style

    def get_by_id(
        self,
        db: Session,
        braid_style_id: int
    ) -> BraidStyle | None:
        return (
            db.query(BraidStyle)
            .filter(BraidStyle.id == braid_style_id)
            .first()
        )

    def get_by_name(
        self,
        db: Session,
        name: str
    ) -> BraidStyle | None:
        return (
            db.query(BraidStyle)
            .filter(BraidStyle.name == name)
            .first()
        )

    def get_all(
        self,
        db: Session
    ) -> list[BraidStyle]:
        return db.query(BraidStyle).all()

    def update(
        self,
        db: Session,
        braid_style: BraidStyle
    ) -> BraidStyle:
        db.commit()
        db.refresh(braid_style)

        return braid_style

    def delete(
        self,
        db: Session,
        braid_style: BraidStyle
    ) -> None:
        db.delete(braid_style)
        db.commit()