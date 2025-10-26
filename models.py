"""포인트 관리 플러그인 데이터베이스 모델"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, Float
from core.database import DBConnect
from core.models import Base


class PointRule(Base):
    """포인트 규칙 테이블"""
    __tablename__ = DBConnect().table_prefix + "point_rule"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    rule_name = Column(String(50), nullable=False, unique=True)  # 규칙 이름 (login, write 등)
    rule_label = Column(String(100), nullable=False)  # 표시 이름
    point_value = Column(Integer, nullable=False, default=0)  # 포인트 값
    is_active = Column(Boolean, default=True)  # 활성화 여부
    description = Column(Text)  # 설명
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)


class PointEvent(Base):
    """포인트 이벤트 테이블"""
    __tablename__ = DBConnect().table_prefix + "point_event"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    event_name = Column(String(100), nullable=False)
    event_type = Column(String(50), nullable=False)  # multiply, bonus, special
    multiplier = Column(Float, default=1.0)  # 배수 (예: 2.0 = 2배)
    bonus_point = Column(Integer, default=0)  # 보너스 포인트
    start_date = Column(DateTime)
    end_date = Column(DateTime)
    is_active = Column(Boolean, default=True)
    target_rules = Column(Text)  # 적용할 규칙들 (JSON)
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.now)


class PointStats(Base):
    """포인트 통계 테이블 (일별)"""
    __tablename__ = DBConnect().table_prefix + "point_stats"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    stat_date = Column(DateTime, nullable=False)
    total_earned = Column(Integer, default=0)  # 총 적립
    total_spent = Column(Integer, default=0)   # 총 사용
    total_users = Column(Integer, default=0)   # 참여 사용자 수
    created_at = Column(DateTime, default=datetime.now)

