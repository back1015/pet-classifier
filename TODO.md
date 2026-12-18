# TODO — 위에서부터 차례대로

체크할 때는 `- [ ]` 를 `- [x]` 로 바꾸세요. 각 단계의 ✅ 확인이 통과하면 다음으로 넘어갑니다.
모든 명령은 `C:\bootcamp_data\pet_classifier` 폴더에서, 가상환경을 켠 상태로 실행해요.

## 0. 환경 준비
- [ ] torch GPU 설치 마무리
- [ ] ✅ `python -c "import torch; print(torch.__version__, torch.cuda.is_available())"` → 끝이 `+cu...` 이고 `True`
- [ ] `tqdm`, `matplotlib` 이 .venv 에 있는지 확인 (`pip list`)

## 1. 설정 — `src/config.py`
- [ ] 경로: 프로젝트 루트, `data/`, `checkpoints/`, `outputs/`
- [ ] 장치 `DEVICE`
- [ ] 데이터 설정: `IMAGE_SIZE`, `IMAGE_MEAN`, `IMAGE_STD`, `TARGET_CLASSES` (노트북 2. 데이터 준비)
- [ ] 하이퍼파라미터: `MODEL_NAME="cnn"`, `BATCH_SIZE=32`, `LEARNING_RATE`, `WEIGHT_DECAY`, `NUM_EPOCHS`, `SEED=0`
- [ ] ✅ `python -c "from src import config; print(config.DEVICE)"`

## 2. 데이터 — `src/dataset.py`
- [ ] `build_transform()`
- [ ] `PetSubset` 클래스 3개 메서드
- [ ] `build_dataloaders()` (학습용만 shuffle)
- [ ] ✅ 배치 하나 꺼내서 images 모양이 `(32, 3, 128, 128)`
      (처음엔 데이터 내려받느라 몇 분 걸림)

## 3. 모델 — `src/models/`
- [ ] `layers.py` 의 `conv_block`
- [ ] `cnn.py` 의 `PetCNN`
- [ ] `__init__.py` 의 `build_model`
- [ ] ✅ `build_model("cnn")` 에 2단계 배치를 넣으면 출력 `(32, 10)`, 파라미터 수 `4,586,506`

## 4. 학습 부품 — `src/engine.py`, `src/utils.py`
- [ ] `train_one_epoch` (loader, loss_fn, optimizer, device 를 매개변수로)
- [ ] `evaluate` → `(평균 손실, 정확도)`
- [ ] `set_seed`, `save_checkpoint`, `load_checkpoint`, `save_history`

## 5. 학습 실행 — `train.py`
- [ ] 1) 준비 2) 에폭 반복 3) 마무리 섹션 채우기
- [ ] 저장 기준 정하기: 검증 손실 최저(정답 방식) 또는 정확도 최고(노트북에서 바꾼 방식)
- [ ] ✅ 먼저 `NUM_EPOCHS = 2` 로 끝까지 도는지 → `checkpoints/` 에 `.pth`, `outputs/` 에 기록 json
- [ ] ✅ `NUM_EPOCHS = 20` 으로 다시 학습, 노트북 결과(정확도 40% 안팎)와 비교

## 6. 그림 — `src/visualize.py`
- [ ] `plot_history` (학습 곡선) → `train.py` 마지막에서 호출
- [ ] `plot_samples` (품종별 사진)
- [ ] `plot_wrong_pairs` (많이 틀린 쌍)
- [ ] ✅ `outputs/` 에 png 생기는지

## 7. 평가 — `evaluate.py`
- [ ] `per_class_accuracy` (품종별 정확도 + 틀린 샘플)
- [ ] `main()` 3개 섹션
- [ ] ✅ `python evaluate.py` 결과의 정확도가 train.py 에서 저장할 때 찍힌 값과 같음

## 8. VGG 추가 — `src/models/`
- [ ] `layers.py` 의 `vgg_block`
- [ ] `vgg.py` 의 `PetVGG`
- [ ] `config.py` 에서 `MODEL_NAME = "vgg"`, `LEARNING_RATE = 0.0001`, `WEIGHT_DECAY = 0.001`
- [ ] ✅ 학습·평가 후 CNN 결과와 비교
- [ ] 저장 파일 이름이 모델마다 달라지게 (예: `pet_cnn.pth`, `pet_vgg.pth`) — CNN 결과를 덮어쓰지 않도록

## 9. 마무리 (선택)
- [ ] CNN vs VGG 결과를 README 에 표로 정리
- [ ] git 에 올릴 거라면 `.gitignore` 확인 (`data/`, `.pth`, `outputs/` 제외)
