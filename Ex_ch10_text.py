
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="자기소개서 & 수업시간표",
    layout="wide",
)

st.title("자기소개서 & 수업시간표")

tab1, tab2 = st.tabs(["자기소개서", "수업시간표"])

# -----------------------
# 1) 자기소개서 탭
# -----------------------
with tab1:
    st.set_page_config(page_title="나의 소개 페이지")

    st.title("나의 소개 페이지")

    st.header("자기소개")
    st.write("안녕하세요, 제 이름은 황성우입니다.")
    st.write("저는 서울대학교 공과대학 건설환경공학부 25학번으로 재학중입니다.")

    st.header("좋아하는 것")
    st.write("저는 농구와 게임을 좋아하고 다양한 개발 활동에도 관심이 있습니다.")
    st.write(
    "가장 자주 방문하는 사이트는 "
    "[유튜브](https://youtube.com) 입니다."
    )   

    st.header("앞으로의 목표")
    st.write("앞으로 다양한 프로젝트를 진행하면서 실력을 키우고 싶습니다.")

    st.subheader("좋아하는 파이썬 코드 예시")
    code = """
    for i in range(3):
        print('Hello, Streamlit!')
    """
    st.code(code, language="python")

    st.subheader("피타고라스 정리")
    st.latex(r"a^2 + b^2 = c^2")

# -----------------------
# 2) 수업시간표 탭
# -----------------------
with tab2:
    st.set_page_config(page_title="나의 수업 시간표")

    st.title("📚 나의 수업 시간표")

    st.header("정적 시간표 (st.table)")

    # 예시 시간표 (원하면 네 실제 시간표로 수정)
    timetable = pd.DataFrame(
        {
            "요일": ["월", "화", "수", "목", "금"],
            "1교시": ["수학", "공강", "수학", "공강", "컴탐"],
            "2교시": ["물리학2", "공강", "물리학2", "베리타스", "컴탐"],
            "3교시": ["전공", "공강", "전공", "베리타스", "수학연습2"],
            "4교시": ["영어", "공강", "영어", "공강", "영어"],
        }
    )

    st.table(timetable)

    st.header("수업 정보 (st.json)")

    class_info = {
        "컴탐": {"교수": "변해선", "강의실": "26동 104호"},
        "영어": {"교수": "허우리", "강의실": "2동 104호"},
        "전공": {"교수": "황진환", "강의실": "43동 201호"},
        "수학": {"교수": "강정수", "강의실": "25동 101호"},
        "수학연습2": {"교수": "남계숙", "강의실": "24동 111호"},
        "물리학 2": {"교수": "문송기", "강의실": "26동 B101호"},
        "베리타스": {"교수": "이찬", "강의실": "62동 201호"},
    }

    st.json(class_info)

    st.header("이번 학기 요약 (st.metric)")

    col1, col2 = st.columns(2)
    with col1:
        st.metric("수강 과목 수", 7)
    with col2:
        st.metric("총 학점", 18, "+3")