# 에이텍 보고서 초안 생성기

주제를 입력하면 OpenAI `gpt-4o` 모델로 에이텍 보고서 초안을 생성하는 Streamlit 웹앱입니다.

## 실행 방법

1. 패키지를 설치합니다.

```bash
pip install -r requirements.txt
```

2. `.env` 파일에 API 키를 설정합니다.

```bash
OPENAI_API_KEY=your_openai_api_key_here
```

3. Streamlit 앱을 실행합니다.

```bash
streamlit run app.py
```

## 주요 기능

- 보고서 제목 입력
- 보고서 목적 선택 또는 직접 입력
- 보고서 대상 선택 또는 직접 입력
- 따뜻한 느낌을 포함한 보고서 스타일 선택
- 목적에 맞는 한국어 보고서 초안 생성
- 생성된 초안 Markdown 다운로드
