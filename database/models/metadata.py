from datetime import datetime

from sqlalchemy import Column, DateTime, Integer
from sqlalchemy.dialects.postgresql import JSONB

from database.models.base import Base


class MetaData(Base):
    __tablename__ = "metadata"
    id: int = Column(Integer, primary_key=True)
    run_date: datetime = Column(DateTime, default=datetime.now, nullable=False)
    meta: JSONB = Column(JSONB, unique=False, nullable=False)
