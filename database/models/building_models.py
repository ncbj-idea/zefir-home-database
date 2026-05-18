from datetime import datetime

from geoalchemy2 import Geometry
from sqlalchemy import Column, DateTime, Float, ForeignKey, Index, Integer, String

from database.core.settings import SRID
from database.models.base import Base


class Voivodeship(Base):
    __tablename__ = "voivodeship"

    id: int = Column(Integer, primary_key=True)
    voivodeship: str = Column(String, nullable=False, unique=True)


class City(Base):
    __tablename__ = "city"

    id: int = Column(Integer, primary_key=True)
    voivodeship_id: int = Column(
        ForeignKey("voivodeship.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=False,
    )
    city: str = Column(String, nullable=False)
    __table_args__ = (
        Index(
            "{}_idx".format(__tablename__),
            "voivodeship_id",
            "city",
            unique=True,
        ),
    )


class Street(Base):
    __tablename__ = "street"

    id: int = Column(Integer, primary_key=True)
    street: str = Column(String, nullable=True)
    __table_args__ = (
        Index(
            "{}_idx".format(__tablename__),
            "street",
            unique=True,
        ),
    )


class AddressPoint(Base):
    __tablename__ = "address_point"

    id: int = Column(Integer, primary_key=True)
    city_id: int = Column(
        ForeignKey("city.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=False,
    )
    street_id: int = Column(
        ForeignKey("street.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=False,
    )
    house_number: str = Column(String, nullable=False)
    geometry: Geometry = Column(Geometry("POINT", srid=SRID), nullable=False)
    postal_code: str = Column(String, nullable=False)

    __table_args__ = (
        Index(
            "{}_idx".format(__tablename__),
            "city_id",
            "street_id",
            "house_number",
            "postal_code",
            unique=True,
        ),
        Index(
            "{}_geom_idx".format(__tablename__),
            "geometry",
            postgresql_using="gist",
            unique=False,
        ),
    )


class BuildingData(Base):
    __tablename__ = "building_data"
    id: int = Column(Integer, primary_key=True)
    address_point_id: int = Column(
        ForeignKey("address_point.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
    )
    area: Float = Column(Float, nullable=False)
    build_date: datetime = Column(DateTime(timezone=False), nullable=True)
    floors_num: int = Column(Integer, nullable=True)
    geometry: Geometry = Column(Geometry("POLYGON"), nullable=False)
    addr_distance: Float = Column(Float, nullable=False)
    __table_args__ = (
        Index(
            "{}_idx".format(__tablename__),
            "address_point_id",
            unique=True,
        ),
        Index(
            "{}_geom_idx".format(__tablename__),
            "geometry",
            unique=False,
            postgresql_using="gist",
        ),
    )
