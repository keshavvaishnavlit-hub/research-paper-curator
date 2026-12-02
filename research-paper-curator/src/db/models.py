from datetime import datetime

from sqlalchemy import JSON, DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from src.db.database import Base

class Paper(Base):
    """SQLAlchemy ORM model representing a research paper."""
    __tablename__ = "papers"

    # Stable paper identifier and unique source identifier used for deduplication.
    id: Mapped[str] = mapped_column(primary_key=True, index=True)
    #The arxiv_id is unique, which is how we'll avoid duplicates when ingesting the same paper twice.
    arxiv_id: Mapped[str] = mapped_column(String(50), unique=True, index=True) #

    # Bibliographic metadata stored from the source paper record.
    title: Mapped[str] = mapped_column(String(500))
    authors: Mapped[str] = mapped_column(String(500))
    abstract: Mapped[str] = mapped_column(Text)
    categories: Mapped[str] = mapped_column(String(200))
    published_date: Mapped[datetime] = mapped_column(DateTime)
    pdf_url: Mapped[str] = mapped_column(String(500))

    # Optional extracted content populated after PDF processing.
    raw_text : Mapped[str] = mapped_column(Text, nullable=True)
    sections : Mapped[dict] = mapped_column(JSON, nullable=True)
    pdf_processed : Mapped[bool] = mapped_column(default=False)

    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())