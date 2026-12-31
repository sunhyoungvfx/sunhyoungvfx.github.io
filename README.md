# luna · ai & 3d lab

오늘의 실제 위상을 보여주는 달이 떠 있는 개인 사이트입니다. 빌드 없이 `index.html`과 `assets` 폴더만으로 동작합니다.

- **작품 추가:** `index.html`의 `CODE`, `IMAGES`, `UNREAL` 배열에 한 줄씩 추가합니다.
- **소개 수정:** `index.html`에서 `소개 자리`를 찾아 바꿉니다.
- **내 PC에서 보기:** 파일을 바로 열면 달이 나오지 않습니다. 이 폴더에서 `python -m http.server`를 실행하고 `http://localhost:8000`을 엽니다.
- **달 표면 데이터:** `assets/moon_relief.jpg`는 `tools/bake_relief.py`로 `tools/moon_disp.png`에서 만든 경사·높이 맵입니다.

달 데이터: [NASA Scientific Visualization Studio, CGI Moon Kit](https://svs.gsfc.nasa.gov/4720)
