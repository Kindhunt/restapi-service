import uuid

from sqlalchemy import Table, Column, UUID, String, MetaData, ForeignKey

metadata = MetaData()

users = Table(
    "users",
    metadata,
    Column("id", UUID(as_uuid=True), default=uuid.uuid4, primary_key=True),
    Column("email", String, unique=True, nullable=False),
    Column("hashed_password", String, nullable=False),
)

tasks = Table(
    "tasks",
    metadata,
    Column("id", UUID(as_uuid=True), default=uuid.uuid4, primary_key=True),
    Column("title", String, nullable=False),
    Column("description", String, nullable=False),
    Column("status_id", ForeignKey("statuses.id"), nullable=False),
    Column("user_id", ForeignKey("users.id"), nullable=False)
)

statuses = Table(
    "statuses",
    metadata,
    Column("id", UUID(as_uuid=True), default=uuid.uuid4, primary_key=True),
    Column("name", String, nullable=False)
)