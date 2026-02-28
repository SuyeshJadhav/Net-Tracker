import datetime
import uuid
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, JSON, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

class Trace(Base):
    __tablename__ = "traces"

    # We use UUIDs so trace links can be hard to guess if we share them
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()), index=True)
    target = Column(String, index=True, nullable=False)
    started_at = Column(DateTime, default=datetime.datetime.utcnow, nullable=False)
    completed = Column(Boolean, default=False)
    source_ip = Column(String, nullable=True)
    metadata_ = Column("metadata", JSON, nullable=True) # avoiding reserved keyword

    # Relationships
    hops = relationship("Hop", back_populates="trace", cascade="all, delete-orphan")

class Hop(Base):
    __tablename__ = "hops"

    id = Column(Integer, primary_key=True, index=True)
    trace_id = Column(String, ForeignKey("traces.id"), nullable=False, index=True)
    hop_number = Column(Integer, nullable=False)
    ip = Column(String, nullable=True)
    hostname = Column(String, nullable=True)
    lat = Column(Float, nullable=True)
    lon = Column(Float, nullable=True)
    city = Column(String, nullable=True)
    country = Column(String, nullable=True)
    asn = Column(String, nullable=True)
    org = Column(String, nullable=True)

    # Relationships
    trace = relationship("Trace", back_populates="hops")
    # rtt_samples = relationship("RTTSample", back_populates="hop", cascade="all, delete-orphan")
