from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Date,
    DateTime,
    ForeignKey,
    CheckConstraint,
    Numeric,
)
from sqlalchemy.dialects.postgresql import JSONB, ARRAY
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from database import Base


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    author = Column(String, nullable=False)
    isbn = Column(String, unique=True)
    publication_year = Column(Integer)
    category = Column(String)
    total_copies = Column(Integer, nullable=False, default=1)
    available_copies = Column(Integer, nullable=False, default=1)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    loans = relationship("Loan", back_populates="book", cascade="all, delete-orphan")
    metadata_entries = relationship(
        "BookMetadata", back_populates="book", cascade="all, delete-orphan"
    )

    __table_args__ = (
        CheckConstraint(
            "available_copies >= 0",
            name="ck_books_available_non_negative",
        ),
    )


class Member(Base):
    __tablename__ = "members"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String, nullable=False)
    last_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    phone = Column(String)
    membership_date = Column(Date, nullable=False, server_default=func.current_date())
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    loans = relationship("Loan", back_populates="member", cascade="all, delete-orphan")


class Loan(Base):
    __tablename__ = "loans"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False)
    member_id = Column(Integer, ForeignKey("members.id", ondelete="CASCADE"), nullable=False)
    loan_date = Column(Date, nullable=False, server_default=func.current_date())
    due_date = Column(Date, nullable=False)
    return_date = Column(Date)
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    book = relationship("Book", back_populates="loans")
    member = relationship("Member", back_populates="loans")

    __table_args__ = (
        CheckConstraint(
            "due_date > loan_date",
            name="ck_loans_due_after_loan",
        ),
    )


class BookMetadata(Base):
    __tablename__ = "book_metadata"

    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id", ondelete="CASCADE"), nullable=False)
    tags = Column(ARRAY(String), default=[])
    extra_info = Column(JSONB)
    rating = Column(Numeric(3, 1))
    created_at = Column(DateTime, nullable=False, server_default=func.now())

    book = relationship("Book", back_populates="metadata_entries")
