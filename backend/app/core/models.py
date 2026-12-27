import uuid
import enum
from sqlalchemy import UUID, Index, Text, DateTime, CHAR, VARCHAR, Enum, CheckConstraint, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey
from datetime import datetime

class Base(DeclarativeBase):
    pass

def primary_key_column():
    return mapped_column(
        UUID(as_uuid=True),
        primary_key=True,
        default=uuid.uuid4,
    )
def created_at_column():
    return mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
def updated_at_column():
    return mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )

class Users(Base):
    __tablename__ = "users"

    id: Mapped[uuid.UUID] = primary_key_column()
    name: Mapped[str] = mapped_column(VARCHAR(20), nullable=False) # SQLインジェクション対策はSQLAlchemyに任せる
    password: Mapped[str] = mapped_column(VARCHAR(255), nullable=False)
    email: Mapped[str] = mapped_column(VARCHAR(255), unique=True, nullable=False)

    notes: Mapped[list["Notes"]] = relationship(back_populates="author")
    tags: Mapped[list["PrivTags"]] = relationship(back_populates="tag_adder")
    invited_notes: Mapped[list["Guests"]] = relationship(back_populates="guest_user")
    settings: Mapped["Settings"] = relationship(back_populates="user")
    __table_args__ = (
        CheckConstraint(
            r"email ~ '^[^@[:space:]]+@[^@[:space:]]+\.[^@[:space:]]+$'",
            name="check_email_format"
        ),
    )

class Notes(Base):
    __tablename__ = "notes"

    id: Mapped[uuid.UUID] = primary_key_column()
    author_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(Text, nullable=False)
    content: Mapped[dict] = mapped_column(JSONB, nullable=False, default={})
    common_auth: Mapped[str] = mapped_column(CHAR(10), nullable=False, default="none")
    created_at: Mapped[datetime] = created_at_column()
    updated_at: Mapped[datetime] = updated_at_column()

    commits: Mapped[list["Commits"]] = relationship(back_populates="note")
    author: Mapped["Users"] = relationship(back_populates="notes")
    tags: Mapped[list["PubTags"]] = relationship(back_populates="tag_adder")
    tags: Mapped[list["PrivTags"]] = relationship(back_populates="tag_adder")
    guest_users: Mapped[list["Guests"]] = relationship(back_populates="note")
    __table_args__ = (
        CheckConstraint(
            r"common_auth IN ('none', 'viewer', 'editor')",
            name="check_common_auth_type"
        ),
    )

class Commits(Base):
    __tablename__ = "commits"

    id: Mapped[uuid.UUID] = primary_key_column()
    note_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("notes.id"), nullable=False, index=True)
    name: Mapped[str] = mapped_column(VARCHAR(100), nullable=False)
    diff: Mapped[dict] = mapped_column(JSONB, nullable=False, default={})
    created_at: Mapped[datetime] = created_at_column()

    note: Mapped["Notes"] = relationship(back_populates="commits")

class Tags(Base):
    __tablename__ = "tags"

    id: Mapped[uuid.UUID] = primary_key_column()
    tag: Mapped[str] = mapped_column(VARCHAR(50), unique=True, nullable=False)

    used: Mapped[list["PubTags"]] = relationship(back_populates="tag")
    used: Mapped[list["PrivTags"]] = relationship(back_populates="tag")

class PubTags(Base):
    __tablename__ = "pub_tags"

    note_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("notes.id"), primary_key=True)
    tag_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("tags.id"), nullable=False)

    note: Mapped["Notes"] = relationship(back_populates="tags")
    tag: Mapped["Tags"] = relationship(back_populates="used")

class PrivTags(Base):
    __tablename__ = "priv_tags"

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    note_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("notes.id"), primary_key=True)
    tag_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("tags.id"), nullable=False)

    tag_adder: Mapped["Users"] = relationship(back_populates="tags")
    note: Mapped["Notes"] = relationship(back_populates="tags")
    tag: Mapped["Tags"] = relationship(back_populates="used")

class Guests(Base):
    __tablename__ = "guests"

    note_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("notes.id"), primary_key=True)
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    auth_type: Mapped[str] = mapped_column(CHAR(10), nullable=False, default="viewer")

    guest_user: Mapped["Users"] = relationship(back_populates="invited_notes")
    note: Mapped["Notes"] = relationship(back_populates="guest_users")
    __table_args__ = (
        Index("ix_guests_user_id_note_id", "user_id", "note_id", unique=True),
        CheckConstraint(
            r"auth_type IN ('none', 'viewer', 'editor', 'operator')",
            name="check_guest_auth_type"
        ),
    )

class Settings(Base):
    __tablename__ = "settings"

    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), primary_key=True)
    language: Mapped[str | None] = mapped_column(CHAR(2), nullable=True, default=None)
    # 対応言語が増えたらここも追加
    dark_mode: Mapped[bool] = mapped_column(nullable=False, default=False)
    color: Mapped[str] = mapped_column(CHAR(6), nullable=False, default="00FFBB")

    user: Mapped["Users"] = relationship(back_populates="settings")
    __table_args__ = (
        CheckConstraint(
            r"language IN ('ja')", # 対応言語が増えたらここも追加
            name="check_language_enum"
        ),
        CheckConstraint(
            r"color ~ '^[0-9A-Fa-f]{6}$'",
            name="check_color_format"
        ),
    )

class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id: Mapped[uuid.UUID] = primary_key_column()
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False, index=True)
    family_id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), nullable=False, index=True)
    created_at: Mapped[datetime] = created_at_column()
    updated_at: Mapped[datetime] = updated_at_column()
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)