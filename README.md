# 뉴스 요약 챗봇

키워드를 입력하면 구글 뉴스에서 관련 뉴스 10건을 찾아 요약해 주는 챗봇입니다.

## 기능

- 키워드로 구글 뉴스 검색 (한국어 기준, 최대 10건)
- 각 뉴스 제목, 출처, 링크, 요약(제공되는 경우) 표시
- 채팅 형태의 UI로 검색 이력 확인

---

## ⭐ Python 없이 실행 (권장)

**설치 없이** 브라우저만 있으면 됩니다.

1. **`index.html`** 파일을 더블클릭하여 브라우저에서 엽니다.
2. 검색창에 키워드를 입력하고 **검색** 버튼을 누릅니다.

- 뉴스 데이터는 CORS 프록시를 통해 구글 뉴스 RSS에서 가져옵니다.
- **파일을 직접 열었을 때** 일부 브라우저는 보안상 네트워크 요청을 막을 수 있습니다. 그럴 경우 아래 방법을 사용하세요.

### 🌐 서버 주소 받기 (start-server.bat 없이 접속)

**배포**하면 어디서든 접속 가능한 웹 주소를 받을 수 있습니다. 로컬 서버를 켤 필요 없이 브라우저에서 그 주소만 열면 됩니다.

| 방법 | 받는 주소 예시 | 설명 |
|------|----------------|------|
| **Netlify** | `https://이름-123.netlify.app` | [app.netlify.com](https://app.netlify.com) → Deploy manually → 프로젝트 폴더 드래그 |
| **GitHub Pages** | `https://아이디.github.io/저장소이름/` | 저장소에 올린 뒤 Settings → Pages → Branch에서 배포 |
| **Vercel** | `https://프로젝트.vercel.app` | [vercel.com](https://vercel.com) → 폴더 또는 저장소 연결 |

자세한 단계는 **`DEPLOY.md`** 를 참고하세요.

### 웹서버로 실행 (로컬 주소)

**`start-server.bat`** 을 더블클릭하면 로컬 웹서버가 켜지고 브라우저가 자동으로 열립니다.

- **웹서버 주소**: `http://localhost:8080`
- Python 또는 Node.js가 있으면 자동으로 서버를 띄우고, 위 주소를 브라우저에서 엽니다.
- 서버를 끄려면 해당 창에서 **Ctrl+C** 를 누르세요.

---

## Python으로 서버 실행 (선택)

Flask 서버를 쓰면 CORS 제한 없이 안정적으로 사용할 수 있습니다.

```bash
pip install -r requirements.txt
python app.py
```

브라우저에서 **http://localhost:5000** 으로 접속합니다.  
(또는 `run.bat` 더블클릭)

- **API**: `POST /api/news` — Body: `{ "keyword": "검색어" }`

## 기술 스택

- **Python 없이**: 단일 HTML + JavaScript, CORS 프록시로 구글 뉴스 RSS 조회
- **Python 사용 시**: Flask, feedparser
- API 키 없이 사용 가능합니다.
