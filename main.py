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
    if sum(st.session_state["hearts"].values()) %
