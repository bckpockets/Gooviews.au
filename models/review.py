from datetime import datetime

from sqlalchemy import Boolean, DateTime, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Review(Base):
    __tablename__ = "reviews"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    google_review_id: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    author_name: Mapped[str] = mapped_column(String(255))
    author_photo_url: Mapped[str] = mapped_column(String(512), default="")
    rating: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text, default="")
    published_at: Mapped[str] = mapped_column(String(64))
    relative_time: Mapped[str] = mapped_column(String(128), default="")
    language: Mapped[str] = mapped_column(String(10), default="en")

    # Response tracking
    ai_response: Mapped[str] = mapped_column(Text, default="")
    response_approved: Mapped[bool] = mapped_column(Boolean, default=False)
    notified: Mapped[bool] = mapped_column(Boolean, default=False)

    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )

    def __repr__(self) -> str:
        return f"<Review {self.author_name} - {self.rating}*>"
