import os
import uuid

from fastapi import UploadFile
from sqlalchemy.orm import Session

from app.models.image import UserImage
from app.repositories.image_repository import ImageRepository


class ImageService:

    ALLOWED_EXTENSIONS = {
        ".jpg",
        ".jpeg",
        ".png",
        ".webp"
    }

    MAX_FILE_SIZE = 5 * 1024 * 1024

    def __init__(self):
        self.image_repository = ImageRepository()

    def upload_image(
        self,
        db: Session,
        user_id: int,
        file: UploadFile
    ) -> UserImage:

        if not file.filename:
            raise ValueError("File name is required")

        extension = os.path.splitext(
            file.filename
        )[1].lower()

        if extension not in self.ALLOWED_EXTENSIONS:
            raise ValueError(
                "Unsupported image format"
            )

        file_content = file.file.read()

        if len(file_content) > self.MAX_FILE_SIZE:
            raise ValueError(
                "Image size must not exceed 5MB"
            )

        unique_filename = (
            f"{uuid.uuid4()}{extension}"
        )

        upload_directory = "uploads"

        os.makedirs(
            upload_directory,
            exist_ok=True
        )

        file_path = os.path.join(
            upload_directory,
            unique_filename
        )

        with open(file_path, "wb") as image_file:
            image_file.write(file_content)

        image = UserImage(
            user_id=user_id,
            image_url=f"/uploads/{unique_filename}",
            original_filename=file.filename,
            status="uploaded"
        )

        return self.image_repository.create(
            db,
            image
        )