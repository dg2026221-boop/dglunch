# main.py
# 두근두근 급식실 - 스트림릿 앱 (1등 메뉴 강조 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.
# 하트가 가장 많은 메뉴는 카드가 반짝이며 강조됩니다.

import random

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖", layout="centered")

# 2. 떠오르는 급식 이모지 만들기
# random.seed(7)을 쓰면 화면이 다시 실행되어도 배치가 똑같이 유지돼요.
random.seed(7)
float_html = ""
food_icons = ["🍚", "🍲", "🐟", "🥬", "🍪", "🍖", "🥢"]
for _ in range(20):  # 이모지 20개
    left = random.randint(0, 100)             # 가로 위치 (0~100%)
    size = random.randint(20, 38)             # 이모지 크기(px)
    duration = random.randint(9, 18)          # 올라가는 데 걸리는 시간(초)
    delay = random.randint(0, 12)             # 시작 시간을 어긋나게 하는 값(초)
    opacity = random.choice([0.4, 0.6, 0.8])  # 투명도
    icon = random.choice(food_icons)          # 이모지 고르기
    float_html += (
        f'<div class="floating-item" style="left:{left}%; font-size:{size}px; '
        f'animation-duration:{duration}s; animation-delay:-{delay}s; '
        f'opacity:{opacity};">{icon}</div>'
    )

# 3. 꾸미기용 CSS
# f""" """ 안에서 CSS의 중괄호는 {{ }} 로 두 번 써야 해요.
st.markdown(
    f"""
    <style>
    /* 전체 배경은 하얀색 */
    .stApp {{
        background-color: #ffffff;
    }}
    [data-testid="stSidebar"] {{
        background-color: #fafafa;
    }}
    h1 {{
        text-align: center;
    }}
    /* 떠오르는 이모지 */
    .floating-item {{
        position: fixed;
        bottom: -50px;
        z-index: 0;
        pointer-events: none;
        animation-name: floatup;
        animation-timing-function: linear;
        animation-iteration-count: infinite;
    }}
    @keyframes floatup {{
        0%   {{ transform: translateY(0) translateX(0); }}
        50%  {{ transform: translateY(-55vh) translateX(25px); }}
        100% {{ transform: translateY(-115vh) translateX(-15px); }}
    }}
    /* 기본 카드 모양 */
    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: #ffffff;
        border: 2px solid #ffe0ea;
        border-radius: 16px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
    }}
    /* 1등 카드 강조: 안에 .winner-mark가 들어 있는 카드만 진한 분홍 테두리 + 빛나는 효과 */
    [data-testid="stVerticalBlockBorderWrapper"]:has(.winner-mark) {{
        background-color: #fff5f8;
        border: 3px solid #e0457b;
        animation: glow 1.6s ease-in-out infinite;
    }}
    @keyframes glow {{
        0%   {{ box-shadow: 0 0 6px rgba(224, 69, 123, 0.35); }}
        50%  {{ box-shadow: 0 0 20px rgba(224, 69, 123, 0.75); }}
        100% {{ box-shadow: 0 0 6px rgba(224, 69, 123, 0.35); }}
    }}
    /* "1등" 배지 모양 */
    .winner-badge {{
        display: inline-block;
        background-color: #e0457b;
        color: white;
        font-size: 14px;
        font-weight: bold;
        padding: 2px 10px;
        border-radius: 12px;
        margin-left: 8px;
        vertical-align: middle;
    }}
    </style>
    {float_html}
    """,
    unsafe_allow_html=True,
)

# 4. 앱 제목
st.title("💖 두근두근 급식실 💖")
st.subheader("12월 3일(목) 점심 메뉴")

# 5. 메뉴 이름과 그림 주소를 짝지어 저장한 딕셔너리
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 6. 하트 수를 저장할 공간 만들기
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}
if "celebrate" not in st.session_state:
    st.session_state["celebrate"] = False


# 7. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킵니다.
    st.session_state["hearts"][menu_name] += 1
    # 전체 하트 수가 10의 배수가 되면 축하 표시를 켭니다.
    if sum(st.session_state["hearts"].values()) % 10 == 0:
        st.session_state["celebrate"] = True


# 8. 사이드바 꾸미기: 꾸미기 옵션을 고르는 곳
st.sidebar.header("🎨 꾸미기 옵션")
show_balloons = st.sidebar.checkbox("하트 10개마다 풍선 효과", value=True)
show_ranking = st.sidebar.checkbox("하트 순위 보기", value=True)
favorite_emoji = st.sidebar.selectbox(
    "버튼 이모지 고르기", ["❤️", "💖", "😋", "⭐", "🔥"]
)
st.sidebar.write("---")
st.sidebar.write("맛있게 먹고, 마음에 드는 메뉴에 하트를 눌러 주세요!")

# 9. 전체 하트 수와 1등 하트 수 계산
total_hearts = sum(st.session_state["hearts"].values())
max_hearts = max(st.session_state["hearts"
