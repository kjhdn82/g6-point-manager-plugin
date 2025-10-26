"""포인트 관리 플러그인 관리자 라우터"""
from datetime import datetime
from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy import func

from core.database import get_db
from core.template import AdminTemplates
from core.models import Member, Point
from ..models import PointRule, PointEvent, PointStats
from ..plugin_config import TEMPLATE_PATH, admin_router_prefix, module_name

admin_router = APIRouter(prefix=admin_router_prefix, tags=[module_name + '_admin'])
templates = AdminTemplates()


@admin_router.get("/point/rules")
async def point_rules(request: Request, db: Session = Depends(get_db)):
    """포인트 규칙 설정 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "1"
    
    rules = db.query(PointRule).order_by(PointRule.id).all()
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/rules.html",
        {
            "request": request,
            "rules": rules,
        }
    )


@admin_router.post("/point/rules/update")
async def update_point_rules(
    request: Request,
    db: Session = Depends(get_db)
):
    """포인트 규칙 업데이트"""
    form_data = await request.form()
    
    for key, value in form_data.items():
        if key.startswith("point_"):
            rule_id = int(key.split("_")[1])
            point_value = int(value) if value else 0
            
            rule = db.query(PointRule).filter(PointRule.id == rule_id).first()
            if rule:
                rule.point_value = point_value
                rule.updated_at = datetime.now()
    
    # 활성화 상태 업데이트
    for key, value in form_data.items():
        if key.startswith("active_"):
            rule_id = int(key.split("_")[1])
            rule = db.query(PointRule).filter(PointRule.id == rule_id).first()
            if rule:
                rule.is_active = True
    
    # 체크 안된 것은 비활성화
    all_rules = db.query(PointRule).all()
    for rule in all_rules:
        if f"active_{rule.id}" not in form_data:
            rule.is_active = False
    
    db.commit()
    
    return RedirectResponse(url="/admin/point/rules?saved=1", status_code=303)


@admin_router.get("/point/stats")
async def point_stats(request: Request, db: Session = Depends(get_db)):
    """포인트 통계 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "2"
    
    from datetime import datetime, timedelta
    
    # 오늘 포인트 통계
    today = datetime.now().date()
    today_points = db.query(Point).filter(
        func.date(Point.po_datetime) == today
    ).all()
    
    today_earned = sum(p.po_point for p in today_points if p.po_point > 0)
    today_spent = sum(abs(p.po_point) for p in today_points if p.po_point < 0)
    
    # 이번 달 통계
    first_day = today.replace(day=1)
    month_points = db.query(Point).filter(
        Point.po_datetime >= first_day
    ).all()
    
    month_earned = sum(p.po_point for p in month_points if p.po_point > 0)
    month_spent = sum(abs(p.po_point) for p in month_points if p.po_point < 0)
    
    # 전체 통계
    all_points = db.query(Point).all()
    total_earned = sum(p.po_point for p in all_points if p.po_point > 0)
    total_spent = sum(abs(p.po_point) for p in all_points if p.po_point < 0)
    
    stats = {
        "today": {"earned": today_earned, "spent": today_spent},
        "month": {"earned": month_earned, "spent": month_spent},
        "total": {"earned": total_earned, "spent": total_spent},
    }
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/stats.html",
        {
            "request": request,
            "stats": stats,
        }
    )


@admin_router.get("/point/ranking")
async def point_ranking(request: Request, db: Session = Depends(get_db)):
    """포인트 랭킹 페이지"""
    request.session["menu_key"] = module_name
    request.session["plugin_submenu_key"] = module_name + "3"
    
    # 포인트 상위 50명
    top_members = db.query(Member).filter(
        Member.mb_point > 0
    ).order_by(Member.mb_point.desc()).limit(50).all()
    
    return templates.TemplateResponse(
        f"{TEMPLATE_PATH}/admin/ranking.html",
        {
            "request": request,
            "members": top_members,
        }
    )
