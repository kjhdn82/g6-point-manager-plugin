"""포인트 관리 플러그인 사용자 라우터"""
from fastapi import APIRouter, Request, Depends
from sqlalchemy.orm import Session

from core.database import get_db
from ..models import PointRule

router = APIRouter()


@router.get("/rules")
async def get_point_rules(db: Session = Depends(get_db)):
    """활성화된 포인트 규칙 조회 API"""
    rules = db.query(PointRule).filter(PointRule.is_active == True).all()
    
    return {
        "rules": [
            {
                "name": rule.rule_name,
                "label": rule.rule_label,
                "point": rule.point_value,
                "description": rule.description
            }
            for rule in rules
        ]
    }


def get_point_by_rule(rule_name: str, db: Session) -> int:
    """규칙 이름으로 포인트 값 가져오기"""
    rule = db.query(PointRule).filter(
        PointRule.rule_name == rule_name,
        PointRule.is_active == True
    ).first()
    
    return rule.point_value if rule else 0
