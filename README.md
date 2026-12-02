# 강의 자료 공유 사이트

## 배포 (GitHub Pages)
1. 이 폴더 전체를 Public 저장소에 올립니다.
2. Settings → Pages → Source: `Deploy from a branch`, Branch: `main` / `/ (root)` → Save
3. 1~2분 뒤 `https://아이디.github.io/저장소명/` 접속

## 자료 추가
1. 폴더에 파일을 올립니다. (예: `실습5/app.py`)
2. `index.html` 상단의 `CONFIG`에 카드 한 줄을 추가합니다.
   ```js
   { name: "실습5", cards: [
     { title: "실습5 - 제목", file: "실습5/app.py", author: "문두현", color: "pink" },
   ]},
   ```
3. 커밋하면 사이트에 자동으로 반영됩니다.

## 로컬 미리보기
파일을 더블클릭해서 열면 카드가 안 보입니다(브라우저 보안 정책).
```bash
python -m http.server 8000
# → http://localhost:8000
```
