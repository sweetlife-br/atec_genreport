import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv()

MODEL_NAME = "gpt-4o"
APP_STATE_KEY = "atec_report_draft_v1"
LEGACY_STATE_KEY = "generated_report"


def get_client() -> OpenAI | None:
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    return OpenAI(api_key=api_key)


def build_prompt(title: str, purpose: str, target: str, style: str) -> str:
    return f"""
당신은 에이텍(Atec)의 보고서 초안을 작성하는 전문 기획자입니다.
아래 조건을 바탕으로 한국어 보고서 초안을 작성하세요.

[보고서 정보]
- 제목: {title}
- 목적: {purpose}
- 대상: {target}
- 스타일: {style}

[작성 지침]
- 전체적으로 따뜻하고 신뢰감 있는 어조를 유지하세요.
- 실제 업무 보고서처럼 바로 다듬어 사용할 수 있는 구조로 작성하세요.
- 추상적인 표현만 나열하지 말고 실행 방향과 기대 효과를 포함하세요.
- 필요하면 합리적인 가정을 사용하되, 과장된 사실은 만들지 마세요.

[출력 형식]
1. 보고서 제목
2. 작성 배경
3. 보고 목적
4. 핵심 내용
5. 추진 방향
6. 기대 효과
7. 마무리 제언
""".strip()


def generate_report(title: str, purpose: str, target: str, style: str) -> str:
    client = get_client()
    if client is None:
        raise RuntimeError(".env 파일에 OPENAI_API_KEY가 설정되어 있지 않습니다.")

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "system",
                "content": "당신은 따뜻하고 명확한 문체로 업무용 보고서 초안을 작성하는 도우미입니다.",
            },
            {
                "role": "user",
                "content": build_prompt(title, purpose, target, style),
            },
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content or ""


st.set_page_config(
    page_title="에이텍 보고서 초안 생성기",
    page_icon="📝",
    layout="centered",
)

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #fff8f0 0%, #fffdf9 45%, #ffffff 100%);
    }
    .main-title {
        padding: 1.2rem 0 0.4rem;
        color: #4b3528;
        font-weight: 800;
    }
    .sub-copy {
        color: #755c4a;
        font-size: 1.05rem;
        line-height: 1.7;
    }
    .warm-card {
        background: rgba(255, 255, 255, 0.78);
        border: 1px solid #f2dcc6;
        border-radius: 18px;
        padding: 1rem 1.2rem;
        margin: 1rem 0;
        box-shadow: 0 8px 24px rgba(145, 98, 55, 0.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("<h1 class='main-title'>에이텍 보고서 초안 생성기</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='sub-copy'>주제와 목적을 입력하면 따뜻하고 신뢰감 있는 톤의 보고서 초안을 생성합니다.</p>",
    unsafe_allow_html=True,
)
st.success("현재 실행 중인 앱: 에이텍 보고서 초안 생성기")

if LEGACY_STATE_KEY in st.session_state:
    del st.session_state[LEGACY_STATE_KEY]

with st.sidebar:
    st.header("설정")
    st.caption(f"사용 모델: {MODEL_NAME}")
    st.caption("앱 식별자: ATEC_REPORT_DRAFT_V1")
    st.info(".env 파일에 OPENAI_API_KEY를 넣어두면 바로 사용할 수 있습니다.")

st.markdown("<div class='warm-card'>", unsafe_allow_html=True)

title = st.text_input(
    "보고서 제목",
    placeholder="예: 고객 지원 서비스 개선 방안",
)

purpose_options = [
    "업무 개선 방향 제안",
    "신규 사업 또는 서비스 기획",
    "성과 공유 및 향후 계획",
    "문제 진단 및 해결 방안",
    "직접 입력",
]
selected_purpose = st.selectbox("보고서 목적", purpose_options)
custom_purpose = ""
if selected_purpose == "직접 입력":
    custom_purpose = st.text_area(
        "보고서 목적 직접 입력",
        placeholder="보고서를 통해 전달하고 싶은 핵심 목적을 입력하세요.",
        height=100,
    )

target_options = [
    "경영진",
    "부서장",
    "실무 담당자",
    "고객사",
    "내부 구성원",
    "직접 입력",
]
selected_target = st.selectbox("보고서 대상", target_options)
custom_target = ""
if selected_target == "직접 입력":
    custom_target = st.text_input("보고서 대상 직접 입력", placeholder="예: 신규 고객사 담당자")

style = st.selectbox(
    "보고서 스타일",
    [
        "따뜻하고 신뢰감 있는 느낌",
        "차분하고 전문적인 느낌",
        "명확하고 실행 중심적인 느낌",
        "친근하고 이해하기 쉬운 느낌",
    ],
)

st.markdown("</div>", unsafe_allow_html=True)

purpose = custom_purpose.strip() if selected_purpose == "직접 입력" else selected_purpose
target = custom_target.strip() if selected_target == "직접 입력" else selected_target

generate_clicked = st.button("보고서 초안 생성", type="primary", use_container_width=True)

if generate_clicked:
    if not title.strip():
        st.warning("보고서 제목을 입력해 주세요.")
    elif not purpose:
        st.warning("보고서 목적을 입력해 주세요.")
    elif not target:
        st.warning("보고서 대상을 입력해 주세요.")
    else:
        with st.spinner("보고서 초안을 작성하고 있습니다..."):
            try:
                report = generate_report(title.strip(), purpose, target, style)
                st.session_state[APP_STATE_KEY] = report
            except Exception as exc:
                st.error(f"보고서 생성 중 오류가 발생했습니다: {exc}")

if APP_STATE_KEY in st.session_state:
    st.subheader("생성된 보고서 초안")
    st.markdown(st.session_state[APP_STATE_KEY])
    st.download_button(
        "초안 다운로드",
        data=st.session_state[APP_STATE_KEY],
        file_name="atec_report_draft.md",
        mime="text/markdown",
        use_container_width=True,
    )
