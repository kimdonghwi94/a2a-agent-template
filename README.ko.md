# A2A 에이전트 템플릿

분산 멀티 에이전트 시스템을 위한 A2A 프로토콜 기반 AI 에이전트 생성 템플릿입니다.

> **포트폴리오 프로젝트용 템플릿** - 김동휘의 MSA 아키텍처에서 Sub Agent를 생성하기 위해 설계됨

[English Documentation](README.md)

## 🎯 목적

이 템플릿은 분산 MSA 아키텍처에서 Sub Agent를 구축하기 위한 표준화된 프레임워크를 제공합니다. 기본 `agent-document-generator` 프로젝트의 검증된 구조를 유지하면서 설정 파일 수정만으로 새로운 에이전트를 빠르게 개발할 수 있습니다.

## 🏗️ MSA 아키텍처 컨텍스트

```
포트폴리오 프로젝트 MSA (11개+ 서버)
├── 웹 페이지 서버
├── 프록시 서버 (보안 및 큐 관리)
├── 호스트 에이전트 서버 (오케스트레이터)
├── 서브 에이전트 서버들 (여러개) ← 이 템플릿이 생성
│   ├── 4.1 웹 분석 및 페이지 생성 에이전트
│   ├── 4.2 RAG + 웹 검색 Q&A 에이전트
│   └── ... (이 템플릿으로 추가 생성 가능)
└── MCP 서버들 (Model Context Protocol)
    ├── 5.1 웹 페이지 분석 MCP
    ├── 5.2 웹 페이지 생성 MCP
    └── 5.3 웹 검색 MCP
```

## 📁 프로젝트 구조

```
a2a-agent-template/
├── src/
│   ├── agent/
│   │   ├── dh_agent.py        # 메인 AI 에이전트 (설정 가능)
│   │   └── __init__.py
│   ├── executor/
│   │   ├── dh_executor.py     # A2A 프로토콜 실행기
│   │   └── __init__.py
│   ├── mcp_client/
│   │   ├── mcp_runner_client.py # MCP Runner 통합
│   │   └── __init__.py
│   ├── prompts/
│   │   ├── prompts.py         # 프롬프트 관리
│   │   ├── general_assistant.txt
│   │   └── __init__.py
│   ├── config.py              # 설정 관리
│   ├── __main__.py            # 템플릿 인식 엔트리 포인트
│   └── __init__.py
├── test/                      # 테스트 디렉토리
├── agent.config.json          # 🔧 메인 설정 파일
├── mcpserver.json             # 🔧 MCP 도구 설정
├── .env.example               # 🔧 환경 변수
├── pyproject.toml             # uv 빌드 설정
└── README.md
```

## 🚀 빠른 시작

### 필수 요구사항

- Python 3.9+
- uv 패키지 매니저
- Google API 키 (Gemini용)
- MCP Runner 서버 (도구 실행용)

### 1. 새 에이전트 생성

```bash
# 템플릿을 새 에이전트 프로젝트로 복사
cp -r a2a-agent-template my-web-analysis-agent
cd my-web-analysis-agent
```

### 2. uv로 의존성 설치

```bash
# 의존성 설치
uv sync

# 또는 개발 모드로 설치
uv sync --dev
```

### 3. 에이전트 설정

`agent.config.json` 편집:

```json
{
  "agent": {
    "name": "웹 분석 에이전트",
    "description": "웹 페이지를 분석하고 콘텐츠를 생성합니다",
    "version": "1.0.0"
  },
  "skills": [
    {
      "id": "web_analysis",
      "name": "웹 분석",
      "description": "웹 페이지 내용과 구조를 분석합니다",
      "tags": ["web", "analysis", "content"]
    }
  ],
  "deployment": {
    "url": "https://my-web-agent.vercel.app/",
    "redirect_url": "https://my-portfolio.github.io/"
  }
}
```

### 4. 환경 변수 설정

```bash
cp .env.example .env
# .env 파일에 API 키들을 입력
```

필수 변수들:
```env
GOOGLE_API_KEY=your_google_gemini_api_key
MCP_RUNNER_URL=https://mcp-host-runner.onrender.com
```

### 5. MCP 도구 설정 (선택사항)

`mcpserver.json` 편집:

```json
{
  "mcpServers": {
    "web-analyzer-mcp": {
      "command": "npx",
      "args": ["-y", "@kimdonghwi94/web-analyzer-mcp"]
    }
  }
}
```

### 6. 에이전트 실행

```bash
# uv로 실행
uv run python -m src

# 또는 가상환경 활성화 후
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows
python -m src
```

에이전트는 `http://localhost:8000`에서 사용 가능합니다.

## 🔧 설정 포인트

### 수정해야 할 핵심 파일들:

1. **`agent.config.json`** - 메인 에이전트 설정
   - 에이전트 이름, 설명, 버전
   - 스킬과 능력
   - 배포 URL

2. **`mcpserver.json`** - MCP 도구 설정
   - MCP 서버 추가/제거
   - 도구 매개변수 설정

3. **`.env`** - 환경 변수
   - API 키들 (Google Gemini)
   - 서버 설정
   - MCP Runner URL

4. **`src/prompts/`** - AI 행동 방식 (선택사항)
   - 시스템 프롬프트 커스터마이징
   - 작업별 프롬프트 추가

## 📝 특정 에이전트 생성하기

### 4.1 웹 분석 및 페이지 생성 에이전트

```json
{
  "agent": {
    "name": "웹 분석 에이전트",
    "description": "웹 페이지를 분석하고 HTML/Markdown 콘텐츠를 생성합니다"
  },
  "skills": [
    {
      "id": "web_page_analysis",
      "name": "웹 페이지 분석",
      "description": "웹 페이지의 내용, 구조, 메타데이터를 심층 분석"
    },
    {
      "id": "content_generation", 
      "name": "콘텐츠 생성",
      "description": "분석된 내용으로부터 HTML과 Markdown 생성"
    }
  ]
}
```

### 4.2 RAG + 웹 검색 Q&A 에이전트

```json
{
  "agent": {
    "name": "RAG QA 에이전트",
    "description": "RAG와 웹 검색을 활용한 지능형 답변 제공"
  },
  "skills": [
    {
      "id": "rag_retrieval",
      "name": "RAG 검색",
      "description": "RAG 기법을 사용한 관련 정보 검색"
    },
    {
      "id": "web_search_qa",
      "name": "웹 검색 Q&A", 
      "description": "실시간 웹 검색을 통한 질문 답변"
    }
  ]
}
```

## 🔌 MCP 통합

템플릿은 완전한 MCP Runner 통합을 포함합니다:

- **자동 도구 발견** - MCP Runner 서버에서 도구 자동 발견
- **AI 기반 도구 선택** - 쿼리 분석 기반 도구 선택
- **에러 핸들링** - LLM으로의 우아한 폴백 처리
- **세션 관리** - 효율적인 도구 사용을 위한 세션 관리

## 🌐 A2A 프로토콜 기능

- **표준 에이전트 카드** 형식으로 에이전트 발견
- **스킬 기반** 능력 선언
- **스트리밍 응답** 실시간 상호작용
- **분산 A2A 생태계**와 호환

## 🛠️ uv를 사용한 개발

### 빌드하기

```bash
# 패키지 빌드
uv build

# 개발 모드로 설치
uv sync --dev

# 테스트 실행
uv run pytest

# 코드 포맷팅
uv run black src/
uv run ruff check src/
```

### 의존성 추가

```bash
# 런타임 의존성 추가
uv add package-name

# 개발 의존성 추가
uv add --dev package-name

# 의존성 업데이트
uv sync
```

## 🧪 에이전트 테스트

```bash
# 에이전트 초기화 테스트
uv run python -c "
import asyncio
from src.agent.dh_agent import DhAgent

async def test():
    agent = DhAgent('테스트 에이전트', '테스트 설명')
    await agent.initialize()
    print(f'✅ 에이전트 준비 완료: {agent.agent_name}')

asyncio.run(test())
"
```

## 📦 배포

1. `agent.config.json`에서 배포 URL 설정
2. Vercel/Railway/Render에 배포
3. 플랫폼에서 환경 변수 설정
4. MCP Runner 서버 접근 가능 확인

## 🎨 고급 커스터마이징

### 커스텀 에이전트 로직

설정을 넘어선 동작이 필요한 경우:
1. `src/agent/dh_agent.py` 편집
2. `src/prompts/prompts.py` 수정
3. `src/prompts/`에 커스텀 프롬프트 파일 추가

### 커스텀 실행기

고급 A2A 통합을 위해:
1. `src/executor/`에 새 실행기 생성
2. `src/__main__.py`에서 import 업데이트

## 📚 템플릿 아키텍처

이 템플릿은 기본 프로젝트의 검증된 아키텍처를 유지합니다:

- ✅ **A2A 프로토콜 통합** - 표준 에이전트 통신
- ✅ **MCP Runner 지원** - 확장 가능한 도구 실행
- ✅ **Google Gemini AI** - 고급 언어 모델
- ✅ **설정 기반** - 쉬운 커스터마이징
- ✅ **프로덕션 준비** - 견고한 에러 처리

## 🤝 기여하기

1. 저장소 포크
2. 피처 브랜치 생성
3. 변경사항 작업
4. 필요시 테스트 추가
5. 풀 리퀘스트 제출

## 📄 라이선스

MIT 라이선스 - 포트폴리오 및 상업적 프로젝트에 자유롭게 사용 가능

## 👨‍💻 작성자

**김동휘**

---

**템플릿 버전:** 1.0.0  
**기반:** agent-document-generator v2.1.0  
**빌드 도구:** uv, A2A Protocol, Google Gemini, MCP Runner

*설정 변경만으로 강력한 AI 에이전트를 생성하세요* ⚡