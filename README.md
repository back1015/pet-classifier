# 반려동물 품종 분류 (Oxford-IIIT Pet, 10품종)

노트북 `p02s05t14_L04_백준용.ipynb` 의 내용을 현업에서 흔히 쓰는 PyTorch 프로젝트 구조의 py 파일로 옮긴 프로젝트입니다.
고양이 5종, 개 5종 사진을 128×128 컬러 이미지로 바꿔서 CNN(PetCNN)과 VGG 스타일 모델(PetVGG)로 분류합니다.

---

## 1. 폴더 구성

```
pet_classifier/
├── train.py              # 실행 시작점 ① 학습
├── evaluate.py           # 실행 시작점 ② 저장한 모델 평가
├── src/
│   ├── config.py         # 경로, 장치, 하이퍼파라미터 같은 설정값
│   ├── dataset.py        # 이미지 변환, PetSubset, DataLoader
│   ├── engine.py         # 1 에폭 학습 / 평가 함수
│   ├── utils.py          # 시드 고정, 가중치 저장·불러오기, 기록 저장
│   ├── visualize.py      # 그래프·사진 그리기
│   └── models/
│       ├── __init__.py   # 모델 이름("cnn", "vgg") → 모델 만들기 (build_model)
│       ├── layers.py     # 여러 모델이 같이 쓰는 부품: conv_block, vgg_block
│       ├── cnn.py        # PetCNN
│       └── vgg.py        # PetVGG
├── checkpoints/          # 학습한 가중치 .pth 저장
├── outputs/              # 학습 기록(json), 그림(png) 저장
├── .gitignore
└── README.md
```

---

## 2. 파일별 역할과 노트북 대응표

| 파일 | 하는 일 | 노트북에서 가져올 곳 |
|---|---|---|
| `src/config.py` | 숫자·경로·장치를 한곳에 모음 | 1. 환경 준비, 2. 데이터 준비의 값들 |
| `src/dataset.py` | transform → PetSubset → DataLoader | 2. 데이터 준비 |
| `src/models/layers.py` | `conv_block`, `vgg_block` | 3. 모델, VGG 추가 |
| `src/models/cnn.py` | `PetCNN` | 3. 모델 |
| `src/models/vgg.py` | `PetVGG` | VGG 모델로 해보자 |
| `src/models/__init__.py` | 이름으로 모델 고르기 | (새로 생긴 부분) |
| `src/engine.py` | `train_one_epoch`, `evaluate` | 4. 학습 함수 |
| `src/utils.py` | 시드, 저장·불러오기, 기록 저장 | 5. 학습, 7. 평가의 저장·불러오기 |
| `src/visualize.py` | 샘플 사진, 학습 곡선, 오답 사진 | 그림 셀들, 6. 학습 곡선 |
| `train.py` | 준비 → 에폭 반복 → 저장 → 기록 | 5. 학습, VGG 학습 |
| `evaluate.py` | 불러오기 → 전체·품종별 정확도 → 오답 분석 | 7. 저장한 모델 평가 |

---

## 3. 왜 이렇게 나누나요? (식당 주방에 비유)

### ① 실행 파일과 부품을 나눈다 (`train.py`, `evaluate.py` ↔ `src/`)
주문을 받는 카운터(실행)와 재료·도구 창고(부품)를 나눈 것과 같습니다.
학습과 평가는 따로 돌리는 경우가 많아서 시작점을 두 개로 둡니다. 실제 기능은 모두 `src/` 안에 있고, 실행 파일은 그 부품을 순서대로 부르기만 해요.

### ② 설정값은 `config.py` 한곳에 (레시피 카드)
노트북에서는 배치 크기, 학습률, 에폭 수가 셀 여기저기에 흩어져 있었습니다.
한곳에 모아 두면 실험할 때 이 파일 하나만 고치면 되고, "이번 실험은 어떤 값이었지?"를 바로 확인할 수 있어요.

### ③ 데이터 / 모델 / 학습을 나눈다 (`dataset.py`, `models/`, `engine.py`)
"무엇을 넣을지", "어떤 모델인지", "어떻게 학습할지"는 바뀌는 때가 서로 다릅니다.
VGG 를 추가할 때 데이터 코드와 학습 코드는 하나도 안 고치고 모델 파일만 하나 늘리면 되는 것이 이 구조의 핵심이에요.

### ④ 모델은 이름으로 고른다 (`models/__init__.py` 의 `build_model`)
`config.py` 에서 `MODEL_NAME = "vgg"` 로 바꾸기만 하면 모델이 바뀝니다.
노트북처럼 모델마다 학습 루프를 복사해서 `vgg_train_losses` 같은 변수를 따로 만들 필요가 없어져요.

### ⑤ 공통 부품은 `layers.py` 로 (같이 쓰는 칼과 도마)
`conv_block`, `vgg_block` 은 여러 모델이 함께 쓸 수 있는 부품이라서 모델 파일과 분리합니다.

### ⑥ 그림은 `visualize.py` 로 (플레이팅 담당)
그림은 계산이 아니라 결과를 보여 주는 일입니다. 학습 기록을 `outputs/` 에 json 으로 저장해 두면, 학습을 다시 돌리지 않고도 그래프를 언제든 다시 그릴 수 있어요.

### ⑦ 결과물 폴더를 따로 (`checkpoints/`, `outputs/`)
`.pth` 와 그림이 코드 사이에 섞이지 않게 하고, `.gitignore` 로 깃에 올라가지 않게 합니다. 가중치 파일은 크기가 커서 보통 깃에 올리지 않아요.

---

## 4. 노트북과 달라지는 점

1. **함수가 필요한 값을 매개변수로 받습니다.**
   노트북의 `train_one_epoch` 는 바깥에 있는 `train_loader`, `device` 를 그냥 가져다 썼어요. 파일이 나뉘면 그 값이 보이지 않으므로 `loader`, `loss_fn`, `optimizer`, `device` 를 매개변수로 받습니다.
2. **실행 코드는 `if __name__ == "__main__":` 아래에 둡니다.**
   다른 파일에서 import 할 때 학습이 저절로 시작되지 않게 하고, 윈도우에서 DataLoader 가 파일을 다시 실행하면서 나는 오류도 막아 줍니다.
3. **import 는 `from src.xxx import ...` 형태로 씁니다.**
   그래서 실행은 꼭 `pet_classifier` 폴더 안에서 해야 해요.

### `src/dataset.py` 에서 한 일

| 이름 | 하는 일 | 노트북과 달라진 점 |
|---|---|---|
| `build_transform()` | 크기 맞추기 → 텐서 변환 → 정규화 묶음 | 변수 대신 함수로 돌려줌. 숫자는 `config` 값 사용 |
| `PetSubset` | 37품종 중 10품종만 골라 라벨을 0~9 로 다시 매김 | 품종 목록을 `config.TARGET_CLASSES` 로 넘겨받음 |
| `build_dataloaders()` | 내려받기 → `PetSubset` → DataLoader 2개 (학습용만 섞기) | 배치 크기는 `config.BATCH_SIZE`. 시드 고정은 여기가 아니라 `train.py` 에서 함 |

- 사진 수: 학습 1000장, 테스트 997장. 배치 크기가 32 라서 둘 다 32묶음입니다.
- 확인은 `python -m src.dataset` 으로 합니다. `python src/dataset.py` 로 실행하면 `src` 를 찾지 못해요.

**자주 나는 경고 (Pylance).** 실행은 되지만 타입힌트 때문에 뜨는 경고입니다.

- `Dataset` 에서 `class_to_idx` 에 액세스할 수 없음 → 타입힌트를 `base: datasets.OxfordIIITPet` 으로 좁힙니다.
- `len(train_loader.dataset)` 의 `Sized` 경고 → 줄 끝에 `# pyright: ignore[reportArgumentType]` 를 붙입니다. `len(train_loader)` 로 바꾸면 경고는 없어지지만 **사진 수가 아니라 묶음 수**가 나옵니다.

---

## 5. 설정값 (`src/config.py`)

실험할 때 고치는 곳은 이 파일 하나입니다. 다른 파일은 `from src import config` 로 불러서 `config.BATCH_SIZE` 처럼 씁니다.

| 구역 | 이름 | 값 | 노트북 출처 / 메모 |
|---|---|---|---|
| 경로 | `ROOT_DIR` | `Path(__file__).resolve().parent.parent` | `pet_classifier` 폴더. 파일 위치 기준이라 어디서 실행해도 같음 |
| | `DATA_DIR` | `ROOT_DIR / "data"` | 노트북 `root="./data"` |
| | `CHECKPOINT_DIR` | `ROOT_DIR / "checkpoints"` | 가중치 `.pth` 저장 |
| | `OUTPUT_DIR` | `ROOT_DIR / "outputs"` | 기록 json, 그림 png 저장 |
| 장치 | `DEVICE` | `get_device()` | cuda → mps → cpu 순서로 고름. 윈도우는 `cuda`, 맥은 `mps` |
| 데이터 | `IMAGE_SIZE` | `(128, 128)` | 2. 데이터 준비 `Resize` |
| | `IMAGE_MEAN` | `(0.485, 0.456, 0.406)` | `Normalize` 평균 (ImageNet) |
| | `IMAGE_STD` | `(0.229, 0.224, 0.225)` | `Normalize` 표준편차 (ImageNet) |
| | `TARGET_CLASSES` | 고양이 5종 + 개 5종 | 순서가 그대로 라벨 0~9 |
| 학습 | `MODEL_NAME` | `"cnn"` | 모델을 갈아 끼우는 스위치 (`"cnn"` / `"vgg"`) |
| | `BATCH_SIZE` | `32` | DataLoader 셀 |
| | `LEARNING_RATE` | `0.001` | 5. 학습 Adam `lr` |
| | `WEIGHT_DECAY` | `0` | CNN 노트북은 미사용. VGG 실험 때 `0.001` |
| | `NUM_EPOCHS` | `20` | 5. 학습 |
| | `SEED` | `0` | `torch.manual_seed(0)` |

설정 확인 (`pet_classifier` 폴더에서):

```powershell
python -c "from src import config; print(config.DEVICE, config.MODEL_NAME, config.WEIGHT_DECAY)"
# 윈도우는 cuda cnn 0, 맥은 mps cnn 0 이 나오면 정상
```

VGG 로 바꿀 때 고치는 값: `MODEL_NAME = "vgg"`, `LEARNING_RATE = 0.0001`, `WEIGHT_DECAY = 0.001`

---

## 6. 실행 방법

### 다 만들고 나면 무엇을 실행하나요?

**실행하는 파일은 `train.py`, `evaluate.py` 두 개뿐입니다.**
`src/` 안의 파일들은 부품이라서 직접 실행하지 않아요. `train.py` 와 `evaluate.py` 가 불러서 씁니다.

| 순서 | 명령 | 하는 일 | 결과물 |
|---|---|---|---|
| 1 | `python train.py` | 모델 학습, 최고 기록일 때 가중치 저장 | `checkpoints/*.pth`, `outputs/` 기록·학습 곡선 |
| 2 | `python evaluate.py` | 저장한 가중치를 불러와 평가 | 전체·품종별 정확도, 많이 틀린 쌍 그림 |

VGG 로 바꿔서 돌리고 싶으면 `src/config.py` 의 `MODEL_NAME` 만 `"vgg"` 로 바꾸고, 위 두 줄을 똑같이 실행하면 됩니다.

### 명령어 전체 순서

```powershell
# 1) 가상환경 켜기 (C:\bootcamp_data 의 .venv 사용)
C:\bootcamp_data\.venv\Scripts\activate

# 2) 프로젝트 폴더로 이동
cd C:\bootcamp_data\pet_classifier

# 3) GPU 를 쓰는지 확인 (True 면 GPU 사용)
python -c "import torch; print(torch.__version__, torch.cuda.is_available())"

# 4) 학습  → checkpoints/ 에 가중치, outputs/ 에 기록·그림 저장
python train.py

# 5) 평가  → 품종별 정확도, 많이 틀린 품종 쌍
python evaluate.py
```

맥에서는 1)과 2)만 다르고, 3)부터는 같습니다. (맥에는 CUDA 가 없어서 3)은 `False` 가 정상이고, 대신 `config.DEVICE` 가 `mps` 로 나옵니다)

```bash
cd ~/Developer/pet-classifier
source .venv/bin/activate
```

맥 가상환경을 처음 만드는 방법은 `CLAUDE.md` 의 "맥과 윈도우 차이"에 있습니다.

- 모델을 바꾸려면 `src/config.py` 의 `MODEL_NAME` 을 `"cnn"` 또는 `"vgg"` 로 바꿉니다.
- 처음 실행할 때 사진 데이터(압축 파일 약 800MB)를 내려받아요. 인터넷 속도에 따라 20분 넘게 걸릴 수 있고, 다음부터는 받아 둔 파일을 씁니다.

---

## 7. 진행 상황 (채우는 순서)

| 순서 | 파일 | 확인 방법 | 상태 |
|---|---|---|---|
| 1 | `src/config.py` | `python -c "from src import config; print(config.DEVICE)"` | ✅ 완료 |
| 2 | `src/dataset.py` | `python -m src.dataset` → images 모양이 `(32, 3, 128, 128)` | ✅ 완료 |
| 3 | `src/models/layers.py`, `cnn.py`, `__init__.py` | 출력 모양이 `(32, 10)` 인지 | ⬜ |
| 4 | `src/engine.py`, `src/utils.py` | | ⬜ |
| 5 | `train.py` | 에폭 1~2 로 줄여서 먼저 끝까지 도는지 | ⬜ |
| 6 | `src/visualize.py`, `evaluate.py` | 그림이 `outputs/` 에 생기는지 | ⬜ |
| 7 | `src/models/vgg.py` | `MODEL_NAME = "vgg"` 로 다시 학습 | ⬜ |
