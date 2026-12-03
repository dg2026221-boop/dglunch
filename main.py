# main.py
# 두근두근 급식실 - 스트림릿 앱 (하얀 배경 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖", layout="centered")

# 2. 꾸미기용 CSS (배경색, 제목 스타일, 카드 테두리)
# CSS는 웹페이지의 색과 모양을 정하는 언어예요.
st.markdown(
    """
    <style>
    /* 전체 배경을 하얀색으로 */
    .stApp {
        background-color: #ffffff;
    }
    /* 사이드바는 연한 분홍색으로 포인트 */
    [data-testid="stSidebar"] {
        background-color: #fff0f5;
    }
    /* 제목 가운데 정렬 + 색 */
    h1 {
        text-align: center;
        color: #e0457b;
    }
    /* 테두리가 있는 상자(메뉴 카드)를 분홍색 테두리 + 둥근 모양으로 */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 2px solid #ffd1e0;
        border-radius: 16px;
        box-shadow: 0 2px 6px rgba(224, 69, 123, 0.12);
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# main.py
# 두근두근 급식실 - 스트림릿 앱 (하얀 배경 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖", layout="centered")

# 2. 꾸미기용 CSS (배경색, 제목 스타일, 카드 테두리)
# CSS는 웹페이지의 색과 모양을 정하는 언어예요.
st.markdown(
    """
    <style>
    /* 전체 배경을 하얀색으로 */
    .stApp {
        background-color: #ffffff;
    }
    /* 사이드바는 연한 분홍색으로 포인트 */
    [data-testid="stSidebar"] {
        background-color: #fff0f5;
    }
    /* 제목 가운데 정렬 + 색 */
    h1 {
        text-align: center;
        color: #e0457b;
    }
    /* 테두리가 있는 상자(메뉴 카드)를 분홍색 테두리 + 둥근 모양으로 */
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 2px solid #ffd1e0;
        border-radius: 16px;
        box-shadow: 0 2px 6px rgba(224, 69, 123, 0.12);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# 3. 앱 제목
st.title("💖 두근두근 급식실 💖")
st.subheader("12월 3일(목) 점심 메뉴")

# 4. 메뉴 이름과 그림 주소를 짝지어 저장한 딕셔너리
menu_images = {
    "친환경잡곡밥": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp",
    "꿀호떡": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp",
    "설렁탕": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp",
    "고등어무조림": "https://greatsong.github.io/screens/meal/d/99642e7234.webp",
    "시금치나물": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp",
    "미트볼데리야끼볶음": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp",
    "배추김치": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp",
}

# 5. 하트 수를 저장할 공간 만들기
# st.session_state는 버튼을 눌러 화면이 다시 실행되어도 값을 기억해 줍니다.
if "hearts" not in st.session_state:
    st.session_state["hearts"] = {menu: 0 for menu in menu_images}
if "celebrate" not in st.session_state:
    st.session_state["celebrate"] = False


# 6. 버튼을 눌렀을 때 실행될 함수
def add_heart(menu_name):
    # 해당 메뉴의 하트 수를 1 증가시킵니다.
    st.session_state["hearts"][menu_name] += 1
    # 전체 하트 수가 10의 배수가 되면 축하 표시를 켭니다.
    if sum(st.session_state["hearts"].values()) % 10 == 0:
        st.session_state["celebrate"] = True


# 7. 사이드바 꾸미기: 꾸미기 옵션을 고르는 곳
st.sidebar.header("🎨 꾸미기 옵션")
show_balloons = st.sidebar.checkbox("하트 10개마다 풍선 효과", value=True)
show_ranking = st.sidebar.checkbox("하트 순위 보기", value=True)
favorite_emoji = st.sidebar.selectbox(
    "버튼 이모지 고르기", ["❤️", "💖", "😋", "⭐", "🔥"]
)
st.sidebar.write("---")
st.sidebar.write("맛있게 먹고, 마음에 드는 메뉴에 하트를 눌러 주세요!")

# 8. 전체 하트 수 계산
total_hearts = sum(st.session_state["hearts"].values())

# 9. 숫자 요약 카드 (전체 하트 수 / 1등 메뉴)
top_menu = max(st.session_state["hearts"], key=st.session_state["hearts"].get)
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

# 10. 메뉴를 한 줄씩 보여 주기: [그림] [메뉴 이름] [하트 버튼]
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

# 11. 하트 순위 TOP 3 보여 주기
if show_ranking:
    st.write("---")
    st.subheader("🏆 하트 순위 TOP 3")
    # 하트 수가 많은 순서로 정렬합니다. (reverse=True는 큰 수부터)
    ranking = sorted(
        st.session_state["hearts"].items(), key=lambda x: x[1], reverse=True
    )
    medals = ["🥇", "🥈", "🥉"]
    for i in range(3):
        name, count = ranking[i]
        st.write(f"{medals[i]} {name} - {count}개")

# 12. 맨 아래 응원 문구
st.caption("당곡고 친구들, 오늘도 맛있는 점심 먹어요! 🍚")
# main.py
# 두근두근 급식실 - 스트림릿 앱 (하트 무늬 배경 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.
# main.py
# 두근두근 급식실 - 스트림릿 앱 (하트 무늬 배경 버전)
# 메뉴 그림과 이름을 보여 주고, 하트 버튼을 누르면 하트 수가 1씩 올라가는 앱입니다.

import streamlit as st

# 1. 페이지 기본 설정 (브라우저 탭에 보이는 제목과 아이콘)
st.set_page_config(page_title="두근두근 급식실", page_icon="💖", layout="centered")

# 2. 배경 무늬 만들기
# SVG는 코드로 그리는 그림이에요. 작은 하트 하나를 그려 두고, 배경에 계속 반복해서 깔아 줍니다.
# 하트 색은 연한 분홍(#ffd1e0)이라서 글자를 가리지 않아요.
heart_svg = (
    "<svg xmlns='http://www.w3.org/2000/svg' width='80' height='80'>"
    "<text x='10' y='35' font-size='26' opacity='0.45'>💖</text>"
    "<text x='45' y='70' font-size='18' opacity='0.35'>🍚</text>"
    "</svg>"
)
# SVG 글자를 웹 주소 안에 넣을 수 있게 바꿔 줍니다. (특수문자 처리)
from urllib.parse import quote
bg_pattern = "data:image/svg+xml," + quote(heart_svg)

# 3. 꾸미기용 CSS (배경 무늬, 제목 스타일, 카드 모양)
# CSS는 웹페이지의 색과 모양을 정하는 언어예요.
# f""" """ 안에서 CSS의 중괄호는 {{ }} 로 두 번 써야 해요.
st.markdown(
    f"""
    <style>
    /* 전체 배경: 하얀색 바탕 위에 하트/밥 무늬를 반복해서 깔기 */
    .stApp {{
        background-color: #ffffff;
        background-image: url("{bg_pattern}");
        background-repeat: repeat;
    }}
    /* 사이드바는 연한 분홍색으로 포인트 */
    [data-testid="stSidebar"] {{
        background-color: #fff0f5;
    }}
    /* 제목: 가운데 정렬 + 분홍색 */
    h1 {{
        text-align: center;
        color: #e0457b;
    }}
    /* 메뉴 카드: 무늬 위에서도 잘 보이도록 흰색 바탕 + 분홍 테두리 */
    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: #ffffff;
        border: 2px solid #ffd1e0;
        border-radius: 16px;
        box-shadow: 0 2px 6px rgba(224, 69, 123, 0.12);
    }}
    </style>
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

  
