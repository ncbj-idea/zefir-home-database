from datetime import datetime
from uuid import uuid4

from geoalchemy2 import Geometry
from sqlalchemy import TIMESTAMP, CheckConstraint, Column, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import INET, JSONB, UUID
from sqlalchemy_utils.types import uuid

from database.core.settings import SRID
from database.models.base import Base


class User(Base):
    __tablename__ = "user"
    id: uuid = Column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    last_ip_address: INET = Column(INET, nullable=False)
    request_count: int = Column(
        Integer,
        CheckConstraint("request_count >= 0", name="check_request_count_positive"),
    )
    last_active: TIMESTAMP = Column(TIMESTAMP, default=datetime.now, nullable=False)


class UserInput(Base):
    __tablename__ = "user_input"
    id: int = Column(Integer, primary_key=True)
    update_time: TIMESTAMP = Column(TIMESTAMP, default=datetime.now, nullable=False)
    opt_name: str = Column(
        String,
        nullable=False,
        default=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"),
    )
    pv_gis_data_id: int = Column(
        ForeignKey("pvgis_data.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
    )
    address_point_id: int = Column(
        ForeignKey("address_point.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
    )
    object_data: JSONB = Column(JSONB, unique=False, nullable=True)
    thermo_data: JSONB = Column(JSONB, unique=False, nullable=True)
    profiles_data: JSONB = Column(JSONB, unique=False, nullable=True)
    technology_data: JSONB = Column(JSONB, unique=False, nullable=True)


class OptResults(Base):
    __tablename__ = "opt_results"
    id: int = Column(Integer, primary_key=True)
    update_time: TIMESTAMP = Column(TIMESTAMP, default=datetime.now, nullable=False)
    base_capacity: JSONB = Column(JSONB, unique=False, nullable=True)
    opt_capacity: JSONB = Column(JSONB, unique=False, nullable=True)
    hourly_data: JSONB = Column(JSONB, unique=False, nullable=True)
    analysis: JSONB = Column(JSONB, unique=False, nullable=True)


class OptData(Base):
    __tablename__ = "opt_data"
    id: int = Column(Integer, primary_key=True)
    user_id: uuid = Column(
        ForeignKey("user.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
        index=True,
    )
    user_input_id: int = Column(
        ForeignKey("user_input.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
    )
    opt_results_id: int = Column(
        ForeignKey("opt_results.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
    )
    opt_config: JSONB = Column(JSONB, unique=False, nullable=True)
    status: int = Column(Integer, index=True, nullable=False, default=-1)


class PvGisData(Base):
    __tablename__ = "pvgis_data"
    id: int = Column(Integer, primary_key=True)
    update_time: TIMESTAMP = Column(TIMESTAMP, default=datetime.now, nullable=False)
    geometry: Geometry = Column(Geometry("POINT", srid=SRID), nullable=False)
    slope: int = Column(Integer, nullable=False)
    azimuth: int = Column(Integer, nullable=False)
    pv_profile: JSONB = Column(JSONB, unique=False, nullable=False)
    temp_profile: JSONB = Column(JSONB, unique=False, nullable=False)
