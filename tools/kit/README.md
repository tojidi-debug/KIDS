# 매일 스토리 영상 도구
- `fin.py story.json`: 장면(움직이는 클립 또는 그림)을 이어 1080x1920 영상으로 만들고 손글씨 자막, 음악, 효과음, 도구 표시를 넣는다. `<out>.mp4`와 확인용 `<out>_check.jpg`가 나온다. 필요: ffmpeg, pillow, numpy, scipy, soundfile, fonttools, Noto Sans CJK.
- story.json 예:
{"out":"/tmp/a","title":"콩이의 하루","label":"AI 이미지 · ChatGPT + 영상 · Gemini","main":"main.jpg","music":1,"title_y":330,
 "shots":[{"src":"s1.ivf","dur":5},{"src":"s2.jpg","dur":2.5}],
 "caps":[[0.1,1.5,"퇴근이다!",300]], "sfx":[[0.2,"up",1]]}
  caps = [시작초, 끝초, 글, 세로 위치(px)], sfx = [초, 이름, 크기], music = 1~8. 마지막에 main 그림과 제목이 1.4초 붙는다.
- 효과음 이름은 `fx/` 폴더의 파일 이름.
- `join.py`: 브라우저에서 읽은 base64 조각을 파일로 합친다.
- `browser.js`: 브라우저 쪽 코드.
글꼴 Gaegu(OFL), 효과음은 Kenney·ESC-50 가운데 CC0 음원과 직접 만든 소리.
