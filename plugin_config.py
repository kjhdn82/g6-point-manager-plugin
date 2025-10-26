"""포인트 관리 플러그인 설정"""
import os

# module_name은 플러그인 폴더 이름
module_name = os.path.basename(os.path.dirname(os.path.realpath(__file__)))

# 라우터 prefix
router_prefix = "/point-manager"
admin_router_prefix = ""

# 템플릿 경로
TEMPLATE_PATH = f"{module_name}/templates"

# 관리자 메뉴
admin_menu = {
    f"{module_name}": [
        {
            "name": "포인트 관리",
            "url": "",
            "tag": "",
        },
        {
            "id": module_name + "1",
            "name": "포인트 규칙 설정",
            "url": "/point/rules",
            "tag": "point_rules",
        },
        {
            "id": module_name + "2",
            "name": "포인트 통계",
            "url": "/point/stats",
            "tag": "point_stats",
        },
        {
            "id": module_name + "3",
            "name": "포인트 랭킹",
            "url": "/point/ranking",
            "tag": "point_ranking",
        },
    ]
}

# 기본 포인트 규칙
DEFAULT_POINT_RULES = {
    # 활동 포인트
    "login": 10,              # 로그인
    "write": 100,             # 게시글 작성
    "comment": 50,            # 댓글 작성
    "read": 0,                # 글 읽기
    "download": -10,          # 다운로드
    
    # 구매 포인트
    "purchase_rate": 5,       # 구매 적립률 (%)
    "review": 200,            # 리뷰 작성
    "referral": 500,          # 추천인 적립
    
    # 이벤트 포인트
    "attendance": 100,        # 출석 체크
    "first_purchase": 1000,   # 첫 구매
    "birthday": 500,          # 생일
}
