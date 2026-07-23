import streamlit as st

st.set_page_config(page_title="My Homepage", page_icon="🏠", layout="wide")

PROFILE = {
    "name": "변윤슬",
    "tagline": "개발자 | 문제를 즐겁게 푸는 사람",
    "location": "Seoul, Korea",
    "email": "hyo@yunakokit.top",
    "github": "https://github.com/yourusername",
    "photo_url": "https://api.dicebear.com/9.x/initials/svg?seed=변윤슬",
}

ABOUT = """
안녕하세요! 저는 새로운 것을 배우고 만드는 것을 좋아하는 개발자입니다.
이 페이지는 저를 소개하는 간단한 개인 홈페이지입니다.
"""

SKILLS = ["Python", "Streamlit", "SQL", "Git", "Data Analysis"]

PROJECTS = [
    {
        "title": "프로젝트 1",
        "desc": "프로젝트에 대한 간단한 설명을 여기에 작성하세요.",
        "link": "https://github.com/yourusername/project1",
    },
    {
        "title": "프로젝트 2",
        "desc": "프로젝트에 대한 간단한 설명을 여기에 작성하세요.",
        "link": "https://github.com/yourusername/project2",
    },
]

with st.sidebar:
    st.image(PROFILE["photo_url"], width=150)
    st.header(PROFILE["name"])
    st.write(PROFILE["tagline"])
    st.write(f"📍 {PROFILE['location']}")
    st.write(f"✉️ {PROFILE['email']}")
    st.write(f"🔗 [GitHub]({PROFILE['github']})")

st.title(f"👋 {PROFILE['name']}의 홈페이지")
st.subheader(PROFILE["tagline"])

st.divider()

st.header("소개")
st.write(ABOUT)

st.header("기술 스택")
cols = st.columns(len(SKILLS))
for col, skill in zip(cols, SKILLS):
    col.metric(label="", value=skill)

st.header("프로젝트")
for project in PROJECTS:
    with st.container(border=True):
        st.subheader(project["title"])
        st.write(project["desc"])
        st.write(f"[자세히 보기]({project['link']})")

st.divider()

st.header("연락하기")
with st.form("contact_form"):
    name = st.text_input("이름")
    message = st.text_area("메시지")
    submitted = st.form_submit_button("보내기")
    if submitted:
        st.success("메시지가 접수되었습니다! (데모용 - 실제 전송 기능은 연결되어 있지 않습니다)")

st.caption("Made with Streamlit ❤️")
