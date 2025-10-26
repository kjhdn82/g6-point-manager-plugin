"""포인트 관리 플러그인"""
__all__ = ["admin", "user"]

from .admin import register_admin_menu, register_admin_router
from .user import register_user_router


def register_plugin():
    """플러그인 활성화시 실행"""
    # 데이터베이스 테이블 생성
    from core.database import DBConnect
    from core.models import Base
    from .models import PointRule, PointEvent, PointStats
    
    try:
        Base.metadata.create_all(
            bind=DBConnect().engine,
            tables=[
                PointRule.__table__,
                PointEvent.__table__,
                PointStats.__table__
            ],
            checkfirst=True
        )
        print("✅ Point Manager tables created successfully")
        
        # 기본 포인트 규칙 생성
        _create_default_rules()
        
    except Exception as e:
        print(f"❌ Point Manager Table Creation Error: {e}")
    
    # 라우터 등록
    register_admin_router()
    register_user_router()


def _create_default_rules():
    """기본 포인트 규칙 생성"""
    from core.database import DBConnect
    from .models import PointRule
    from .plugin_config import DEFAULT_POINT_RULES
    
    try:
        with DBConnect().sessionLocal() as db:
            # 이미 규칙이 있으면 생성하지 않음
            if db.query(PointRule).count() > 0:
                return
            
            # 기본 규칙 생성
            rules = [
                PointRule(rule_name="login", rule_label="로그인", point_value=DEFAULT_POINT_RULES["login"], description="일일 최초 로그인시"),
                PointRule(rule_name="write", rule_label="게시글 작성", point_value=DEFAULT_POINT_RULES["write"], description="게시글 작성시"),
                PointRule(rule_name="comment", rule_label="댓글 작성", point_value=DEFAULT_POINT_RULES["comment"], description="댓글 작성시"),
                PointRule(rule_name="download", rule_label="파일 다운로드", point_value=DEFAULT_POINT_RULES["download"], description="첨부파일 다운로드시"),
                PointRule(rule_name="purchase_rate", rule_label="구매 적립률(%)", point_value=DEFAULT_POINT_RULES["purchase_rate"], description="상품 구매금액의 N%"),
                PointRule(rule_name="review", rule_label="리뷰 작성", point_value=DEFAULT_POINT_RULES["review"], description="상품 리뷰 작성시"),
                PointRule(rule_name="attendance", rule_label="출석 체크", point_value=DEFAULT_POINT_RULES["attendance"], description="일일 출석 체크시"),
            ]
            
            db.add_all(rules)
            db.commit()
            print("✅ Default point rules created")
            
    except Exception as e:
        print(f"❌ Default rules creation error: {e}")


def unregister_plugin():
    """플러그인 비활성화시 실행"""
    pass
