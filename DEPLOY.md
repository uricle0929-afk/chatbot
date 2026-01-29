# 서버 주소 받기 (start-server.bat 없이 접속)

아래 방법 중 하나로 배포하면 **항상 접속 가능한 웹 주소**를 받을 수 있습니다.  
로컬에서 서버를 켤 필요 없이 브라우저에서 해당 주소만 열면 됩니다.

---

## 방법 1: Netlify (가장 간단)

1. **https://app.netlify.com** 접속 후 로그인(무료 가입 가능).
2. **"Sites"** 메뉴에서 **"Add new site"** → **"Deploy manually"** 선택.
3. **`index.html`이 있는 프로젝트 폴더 전체**를 드래그해서 올리거나, 폴더를 ZIP으로 압축한 뒤 그 ZIP을 올립니다.
4. 배포가 끝나면 **자동으로 생성된 주소**가 표시됩니다.  
   예: `https://random-name-12345.netlify.app`
5. 이 주소를 브라우저 주소창에 넣으면 어디서든 접속할 수 있습니다.

---

## 방법 2: GitHub Pages

1. **GitHub**에서 새 저장소(repository)를 만듭니다.
2. 이 프로젝트 폴더의 파일들을 저장소에 올립니다.  
   (반드시 **`index.html`**이 저장소 **맨 위(루트)** 에 있어야 합니다.)
3. 저장소 페이지에서 **Settings** → **Pages** 로 이동.
4. **Source**에서 **"Deploy from a branch"** 를 선택하고, **Branch**는 `main`(또는 `master`), **Folder**는 **`/ (root)`** 로 설정한 뒤 저장합니다.
5. 몇 분 후 아래 주소로 접속할 수 있습니다.  
   **`https://<당신의GitHub아이디>.github.io/<저장소이름>/`**  
   예: `https://myuser.github.io/chat-bot/`

---

## 방법 3: Vercel

1. **https://vercel.com** 접속 후 로그인(무료 가입 가능).
2. **"Add New"** → **"Project"** 에서 이 폴더를 올리거나, GitHub 저장소를 연결합니다.
3. 배포가 끝나면 **프로젝트 URL**이 생성됩니다.  
   예: `https://chat-bot-xxx.vercel.app`

---

## 요약

| 방법       | 받는 주소 예시                          | 특징                    |
|------------|-----------------------------------------|-------------------------|
| Netlify    | `https://이름-123.netlify.app`         | 드래그 앤 드롭으로 간단 |
| GitHub Pages | `https://아이디.github.io/저장소이름/` | GitHub 사용 시 적합     |
| Vercel     | `https://프로젝트.vercel.app`           | 저장소 연결 시 자동 배포 |

위 주소 중 하나만 브라우저에 입력하면, **start-server.bat을 실행하지 않아도** 같은 PC·다른 기기에서 모두 접속할 수 있습니다.
