# CLAUDE.md — 작업 규칙과 진행 상황

맥과 윈도우 두 PC에서 이어서 작업하기 위한 문서입니다. 사람도 읽고, Claude도 작업을 시작할 때 읽습니다.
폴더 구조와 설정값 설명은 `README.md`, 단계별 할 일은 `TODO.md`에 있습니다.

## 1. 프로젝트 소개

부트캠프 노트북 `p02s05t14_L04_백준용.ipynb`(Oxford-IIIT Pet 10품종, PetCNN + PetVGG)를 파이썬 파일 프로젝트로 옮기는 중입니다.
노트북 원본은 윈도우의 `C:\bootcamp_data`에 있고, 이 저장소에는 없습니다.

## 2. 작업 방식 (Claude가 지킬 규칙)

- 코드는 사용자가 직접 옮깁니다. Claude는 `TODO.md` 순서대로 노트북의 어느 셀을 어느 파일·함수로 옮길지와 바꿔야 할 점을 짚어 주고, 옮긴 코드를 리뷰합니다.
- 코드 작성은 사용자가 써 달라고 할 때만 합니다.
- 커밋과 푸시는 사용자가 직접 합니다. 사용자가 올려 달라고 할 때만 Claude가 합니다.
- 패키지 설치와 학습 실행은 사용자가 합니다.
- 설명은 쉬운 비유를 먼저 들고, 줄임말을 쓰지 않습니다. 코드는 한 덩어리로 보여 줍니다.
- 파이썬은 최신 문법과 타입힌트를 씁니다.
- 한 단계가 끝날 때마다 `README.md`의 "진행 상황" 표와 이 문서의 "진행 상황"을 함께 고칩니다.

## 3. 두 PC 동기화 규칙

1. 작업을 시작하기 전에 `git pull`
2. 작업이 끝나면 커밋하고 `git push` (올리지 않으면 다른 PC에서 보이지 않습니다)

- 커밋 메시지 앞머리: `feat:` 코드 추가, `fix:` 오류 수정, `refactor:` 구조 정리, `docs:` 문서, `chore:` 기타
- 코드 변경과 문서 변경은 나눠서 커밋합니다.
- `.venv/`, `data/`, `checkpoints/*.pth`, `outputs/`는 git에 올라가지 않아 PC마다 따로 생깁니다. 데이터는 처음 실행할 때 내려받고, 학습 결과는 PC마다 다시 학습해야 합니다.

## 4. 맥과 윈도우 차이

| 항목 | 윈도우 | 맥 |
|---|---|---|
| 프로젝트 폴더 | `C:\bootcamp_data\pet_classifier` | `~/Developer/pet-classifier` |
| 가상환경 켜기 | `C:\bootcamp_data\.venv\Scripts\activate` | 프로젝트 폴더에서 `source .venv/bin/activate` |
| `config.DEVICE` | `cuda` (GPU) | `mps` (애플 GPU) |
| 경로 구분자 | `\` | `/` (코드는 `Path`를 써서 신경 쓰지 않아도 됨) |

맥 가상환경을 처음 만들 때(프로젝트 폴더에서):

```bash
uv venv --python 3.12 .venv
source .venv/bin/activate
uv pip install torch torchvision matplotlib tqdm
```

- 맥에 기본으로 있는 파이썬은 3.9.6입니다. 이 프로젝트의 `Path | None` 타입힌트는 3.10 이상에서만 동작하므로 버전을 지정해서 만듭니다.
- `config.py`의 `get_device()`가 `cuda` → `mps` → `cpu` 순서로 쓸 수 있는 장치를 고릅니다. PC를 옮겨도 코드를 고칠 필요가 없습니다.
- 같은 시드를 써도 `cuda`와 `mps`의 학습 결과는 조금 다를 수 있습니다.
- 윈도우에서 DataLoader의 `num_workers`를 1 이상으로 쓰려면 실행 파일에 `if __name__ == "__main__":`이 꼭 있어야 합니다.

## 5. 진행 상황

| 단계 | 내용 | 상태 |
|---|---|---|
| 0 | 환경 준비 | ✅ 완료 (윈도우 GPU용 torch, 맥 `.venv`) |
| 1 | `src/config.py` | ✅ 완료 (2026-12-18, 맥 GPU 처리 추가 2026-12-21) |
| 2 | `src/dataset.py` | ✅ 완료 (2026-12-21) |
| 3 | `src/models/` | ⬜ **다음 할 일**: 노트북 "3. 모델"의 `conv_block` → `PetCNN` → `build_model` 순서로 옮기기 |
| 4~8 | 학습, 그림, 평가, VGG | ⬜ `TODO.md` 순서대로 |

## 6. 자주 나는 오류

- **`zsh: command not found: python`** (맥): 가상환경이 꺼져 있는 것입니다. 프로젝트 폴더에서 `source .venv/bin/activate`를 실행합니다.
- **`ModuleNotFoundError: No module named 'src'`**: 다른 폴더에서 실행한 것입니다. 프로젝트 폴더로 이동한 뒤 실행합니다.
- **`AttributeError: module 'src.config' has no attribute 'DEVICE'`**: 파일은 찾았지만 그 안에 값이 없습니다. 아직 안 썼거나 저장하지 않은 것입니다.

## 7. 배운 점

- **`ROOT_DIR`에 `.parent`를 두 번 쓰는 이유**: `config.py` → `src` → 프로젝트 폴더로 두 칸 올라가기 때문입니다.
- **`config.py`에 `print`를 두지 않는 이유**: 다른 파일이 import할 때마다 찍힙니다. 값은 아래 명령으로 확인합니다.

  ```bash
  python -c "from src import config; print(config.DEVICE, config.MODEL_NAME, config.WEIGHT_DECAY)"
  ```

  파일 맨 아래에 `if __name__ == "__main__":` 블록을 만들고 그 안에 `print`를 넣어도 됩니다. 이때는 `python -m src.config`로 실행합니다. `-m`은 `src`를 패키지로 인식하게 해 줍니다.
- **설정값 이름이 대문자인 이유**: 실행 중에 바꾸지 않는 값이라는 약속입니다.
- **타입힌트**: 튜플은 칸마다 타입을 적고(`tuple[int, int]`, `tuple[float, float, float]`), 리스트는 하나만 적습니다(`list[str]`). 길이가 정해지지 않은 튜플은 `tuple[float, ...]`입니다.
- **실행하는 파일은 `train.py`, `evaluate.py` 둘뿐**: `src/` 안의 파일은 불러서 쓰는 부품입니다.
- **새 모델을 추가하는 순서**
  1. `src/models/새파일.py`에 클래스를 만듭니다.
  2. `src/models/__init__.py`의 `MODELS` 딕셔너리에 한 줄 추가합니다.
  3. `src/config.py`의 `MODEL_NAME`을 바꿉니다.

  저장 파일 이름에는 모델 이름을 넣습니다(`pet_cnn.pth`, `pet_vgg.pth`). 그래야 앞 모델의 결과를 덮어쓰지 않습니다.
