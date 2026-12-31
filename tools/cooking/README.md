# 자연 속 요리 이야기 도구
- `up.mjs`: Figma 미리보기(205x256)를 4배로 키운다. 준비: `npm i @tensorflow/tfjs @tensorflow/tfjs-backend-wasm @upscalerjs/esrgan-thick`. 사용: `node up.mjs esrgan-thick a.jpg` (장당 약 1분) → `a_esrgan-thick.png`
- `card5.py`: 레시피 한 장(1080x1920)과 장면 시안. 재료·순서 글과 그림 이름을 바꿔 쓴다. 글자 도우미는 `tools/cards/mk10.py`.
- `film.py`: 장면 그림을 움직이는 영상으로 만든다(카메라 이동, 김, 눈, 물결 반짝임, 기름 윤기). 위쪽 `S` 목록이 장면표: 그림 이름, 길이, 가로·세로 이동, 확대, 효과, 자막. `python3 film.py pv`는 미리 보기(/tmp/pv.jpg), 인자 없이 실행하면 `film_v.mp4`.
- `aud.py`: 장면 길이에 맞춰 파도·칼질·볶는 소리·끓는 소리와 배경음(우쿨렐레와 종)을 만든다. `D` 목록과 전환 시간을 film.py와 같게 맞춘다.
- 합치기: `ffmpeg -i film_v.mp4 -i film.wav -c:v copy -af loudnorm=I=-18:TP=-1.5:LRA=9 -ar 44100 -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4`
- `ref/`: 주인공, 식탁, 썰기, 끓이기, 텃밭, 일출의 기준 그림(얼굴과 그림체를 맞출 때 본다).
- 경로가 /home/claude/recipe 와 /home/claude/tojidi-debug/kids 로 적혀 있으니 다른 곳에서 쓰면 바꾼다.
