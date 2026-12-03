# main.py
# 두근두근 급식실 - 스트림릿 앱 (떠오르는 하트 배경 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.

import random

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖", layout="centered")

# 2. 떠오르는 하트 만들기
# 하트마다 위치, 크기, 올라가는 속도, 시작 시간을 무작위로 정해 자연스럽게 보이게 해요.
# random.seed(7)을 쓰면 화면이 다시 실행되어도 하트 배치가 똑같이 유지돼요.
random.seed(7)
hearts_html = ""
heart_icons = ["💖", "💗", "💕", "❤️"]
for _ in range(20):  # 하트 20개
    left = random.randint(0, 100)             # 가로 위치 (0~100%)
    size = random.randint(16, 34)             # 하트 크기(px)
    duration = random.randint(9, 18)          # 올라가는 데 걸리는 시간(초)
    delay = random.randint(0, 12)             # 시작 시간을 어긋나게 하는 값(초)
    opacity = random.choice([0.4, 0.6, 0.8])  # 투명도
    icon = random.choice(heart_icons)         # 하트 모양 고르기
    hearts_html += (
        f'<div class="floating-heart" style="left:{left}%; font-size:{size}px; '
        f'animation-duration:{duration}s; animation-delay:-{delay}s; '
        f'opacity:{opacity};">{icon}</div>'
    )

# 3. 꾸미기용 CSS (하트 애니메이션, 제목 스타일, 카드 모양)
# CSS는 웹페이지의 색과 모양을 정하는 언어예요.
# f""" """ 안에서 CSS의 중괄호는 {{ }} 로 두 번 써야 해요.
st.markdown(
    f"""
    <style>
    /* 전체 배경은 하얀색 그대로 */
    .stApp {{
        background-color: #ffffff;
    }}
    /* 사이드바도 색 없이 깔끔하게 */
    [data-testid="stSidebar"] {{
        background-color: #fafafa;
    }}
    /* 제목: 가운데 정렬 */
    h1 {{
        text-align: center;
    }}
    /* 떠오르는 하트: 화면 아래에서 위로 올라가며 살짝 흔들리는 애니메이션 */
    .floating-heart {{
        position: fixed;          /* 스크롤해도 화면에 고정 */
        bottom: -50px;            /* 화면 아래쪽 바깥에서 시작 */
        z-index: 0;               /* 글자보다 뒤쪽에 깔기 */
        pointer-events: none;     /* 하트가 버튼 클릭을 막지 않게 */
        animation-name: floatup;
        animation-timing-function: linear;
        animation-iteration-count: infinite;
    }}
    @keyframes floatup {{
        0%   {{ transform: translateY(0) translateX(0); }}
        50%  {{ transform: translateY(-55vh) translateX(25px); }}
        100% {{ transform: translateY(-115vh) translateX(-15px); }}
    }}
    /* 메뉴 카드: 하트가 뒤에 지나가도 글자가 잘 보이도록 흰색 바탕 + 연한 분홍 테두리 */
    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: #ffffff;
        border: 2px solid #ffe0ea;
        border-radius: 16px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
    }}
    </style>
    {hearts_html}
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
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 줍니다.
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

# 9. 전체 하트 수 계산
total_hearts = sum(st.session_state["hearts"].values())

# 10. 숫자 요약 카드 (전체 하트 수 / 1등 메뉴)
top_menu = max(st.session_state["hearts"], key=st.session_state["hearts"].get)
with st.container(border=True):
    col_a, col_b = st.columns(2)
    col_a.metric("전체 하트 수", f"{total_hearts}개")
    if total_hearts > 0:
        col_b.metric("현재 1등 메뉴", top_menu)
    else:
        col_b.metric("현재 1등 메뉴", "아직 없어요")

# 풍선 효과: 하트를 눌러 10의 배수가 된 직후 한 번만 보여 줍니다.
if st.session_state["celebrate"]:
    if show_balloons:
        st.balloons()
    st.session_state["celebrate"] = False

st.write("")  # 빈 줄로 간격 주기

# 11. 메뉴를 한 줄씩 보여 주기: [그림] [메뉴 이름] [하트 버튼]
for menu, image_url in menu_images.items():
    # border=True: 메뉴 한 줄을 테두리 상자(카드)로 감쌉니다.
    with st.container(border=True):
        col_img, col_name, col_btn = st.columns([1, 2, 1], vertical_alignment="center")

        # 왼쪽 칸: 메뉴 그림
        with col_img:
            st.image(image_url, use_container_width=True)

        # 가운데 칸: 메뉴 이름
        with col_name:
            st.markdown(f"### 🍽️ {menu}")

        # 오른쪽 칸: 하트 버튼 (버튼 글자에 하트 수가 함께 보입니다.)
        with col_btn:
            st.button(
                f"{favorite_emoji} {st.session_state['hearts'][menu]}",
                key=f"btn_{menu}",
                on_click=add_heart,
                args=(menu,),
            )

# 12. 하트 순위 TOP 3 보여 주기
if show_ranking:
    with st.container(border=True):
        st.subheader("🏆 하트 순위 TOP 3")
        # 하트 수가 많은 순서로 정렬합니다. (reverse=True는 큰 수부터)
        ranking = sorted(
            st.session_state["hearts"].items(), key=lambda x: x[1], reverse=True
        )
        medals = ["🥇", "🥈", "🥉"]
        for i in range(3):
            name, count = ranking[i]
            st.write(f"{medals[i]} {name} - {count}개")

# main.py
# 두근두근 급식실 - 스트림릿 앱 (떠오르는 하트 배경 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.

import random

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖", layout="centered")

# 2. 떠오르는 하트 만들기
# 하트마다 위치, 크기, 올라가는 속도, 시작 시간을 무작위로 정해 자연스럽게 보이게 해요.
# random.seed(7)을 쓰면 화면이 다시 실행되어도 하트 배치가 똑같이 유지돼요.
random.seed(7)
hearts_html = ""
heart_icons = ["💖", "💗", "💕", "❤️"]
for _ in range(20):  # 하트 20개
    left = random.randint(0, 100)             # 가로 위치 (0~100%)
    size = random.randint(16, 34)             # 하트 크기(px)
    duration = random.randint(9, 18)          # 올라가는 데 걸리는 시간(초)
    delay = random.randint(0, 12)             # 시작 시간을 어긋나게 하는 값(초)
    opacity = random.choice([0.4, 0.6, 0.8])  # 투명도
    icon = random.choice(heart_icons)         # 하트 모양 고르기
    hearts_html += (
        f'<div class="floating-heart" style="left:{left}%; font-size:{size}px; '
        f'animation-duration:{duration}s; animation-delay:-{delay}s; '
        f'opacity:{opacity};">{icon}</div>'
    )

# 3. 꾸미기용 CSS (하트 애니메이션, 제목 스타일, 카드 모양)
# CSS는 웹페이지의 색과 모양을 정하는 언어예요.
# f""" """ 안에서 CSS의 중괄호는 {{ }} 로 두 번 써야 해요.
st.markdown(
    f"""
    <style>
    /* 전체 배경은 하얀색 그대로 */
    .stApp {{
        background-color: #ffffff;
    }}
    /* 사이드바도 색 없이 깔끔하게 */
    [data-testid="stSidebar"] {{
        background-color: #fafafa;
    }}
    /* 제목: 가운데 정렬 */
    h1 {{
        text-align: center;
    }}
    /* 떠오르는 하트: 화면 아래에서 위로 올라가며 살짝 흔들리는 애니메이션 */
    .floating-heart {{
        position: fixed;          /* 스크롤해도 화면에 고정 */
        bottom: -50px;            /* 화면 아래쪽 바깥에서 시작 */
        z-index: 0;               /* 글자보다 뒤쪽에 깔기 */
        pointer-events: none;     /* 하트가 버튼 클릭을 막지 않게 */
        animation-name: floatup;
        animation-timing-function: linear;
        animation-iteration-count: infinite;
    }}
    @keyframes floatup {{
        0%   {{ transform: translateY(0) translateX(0); }}
        50%  {{ transform: translateY(-55vh) translateX(25px); }}
        100% {{ transform: translateY(-115vh) translateX(-15px); }}
    }}
    /* 메뉴 카드: 하트가 뒤에 지나가도 글자가 잘 보이도록 흰색 바탕 + 연한 분홍 테두리 */
    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: #ffffff;
        border: 2px solid #ffe0ea;
        border-radius: 16px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
    }}
    </style>
    {hearts_html}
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
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 줍니다.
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

# 9. 전체 하트 수 계산
total_hearts = sum(st.session_state["hearts"].values())

# 10. 숫자 요약 카드 (전체 하트 수 / 1등 메뉴)
top_menu = max(st.session_state["hearts"], key=st.session_state["hearts"].get)
with st.container(border=True):
    col_a, col_b = st.columns(2)
    col_a.metric("전체 하트 수", f"{total_hearts}개")
    if total_hearts > 0:
        col_b.metric("현재 1등 메뉴", top_menu)
    else:
        col_b.metric("현재 1등 메뉴", "아직 없어요")

# 풍선 효과: 하트를 눌러 10의 배수가 된 직후 한 번만 보여 줍니다.
if st.session_state["celebrate"]:
    if show_balloons:
        st.balloons()
    st.session_state["celebrate"] = False

st.write("")  # 빈 줄로 간격 주기

# 11. 메뉴를 한 줄씩 보여 주기: [그림] [메뉴 이름] [하트 버튼]
for menu, image_url in menu_images.items():
    # border=True: 메뉴 한 줄을 테두리 상자(카드)로 감쌉니다.
    with st.container(border=True):
        col_img, col_name, col_btn = st.columns([1, 2, 1], vertical_alignment="center")

        # 왼쪽 칸: 메뉴 그림
        with col_img:
            st.image(image_url, use_container_width=True)

        # 가운데 칸: 메뉴 이름
        with col_name:
            st.markdown(f"### 🍽️ {menu}")

        # 오른쪽 칸: 하트 버튼 (버튼 글자에 하트 수가 함께 보입니다.)
        with col_btn:
            st.button(
                f"{favorite_emoji} {st.session_state['hearts'][menu]}",
                key=f"btn_{menu}",
                on_click=add_heart,
                args=(menu,),
            )

# 12. 하트 순위 TOP 3 보여 주기
if show_ranking:
    with st.container(border=True):
        st.subheader("🏆 하트 순위 TOP 3")
        # 하트 수가 많은 순서로 정렬합니다. (reverse=True는 큰 수부터)
        ranking = sorted(
            st.session_state["hearts"].items(), key=lambda x: x[1], reverse=True
        )
        medals = ["🥇", "🥈", "🥉"]
        for i in range(3):
            name, count = ranking[i]
            st.write(f"{medals[i]} {name} - {count}개")

# 13. 맨 아래 응원 문구
st.caption("당곡고 친구들, 오늘도 맛있는 점심 먹어요! 🍚")
