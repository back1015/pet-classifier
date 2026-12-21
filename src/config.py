"""프로젝트 전체에서 쓰는 설정값을 한곳에 모아 둔 파일.

노트북에서 셀 여기저기에 흩어져 있던 숫자(배치 크기, 학습률 등)를 모읍니다.
실험할 때는 이 파일만 고치면 됩니다.
"""

from pathlib import Path

import torch

# ── 1. 경로 ──────────────────────────────────────────────
# python -c "from src import config; print(config.ROOT_DIR)"
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
CHECKPOINT_DIR = ROOT_DIR / "checkpoints"
OUTPUT_DIR = ROOT_DIR / "outputs"

# ── 2. 장치 ──────────────────────────────────────────────
"""맥과 윈도우는 GPU 설정이 상이하여 설정이 필요함"""


def get_device() -> torch.device:
    if torch.cuda.is_available():
        return torch.device("cuda")
    if torch.backends.mps.is_available():
        return torch.device("mps")
    return torch.device("cpu")


DEVICE = get_device()

# ── 3. 데이터 설정 ────────────────────────────────────────
IMAGE_SIZE: tuple[int, int] = (128, 128)
IMAGE_MEAN: tuple[float, float, float] = (0.485, 0.456, 0.406)
IMAGE_STD: tuple[float, float, float] = (0.229, 0.224, 0.225)
TARGET_CLASSES: list[str] = [
    "Abyssinian",
    "Bengal",
    "Persian",
    "Russian Blue",
    "Sphynx",
    "Beagle",
    "Boxer",
    "Pomeranian",
    "Pug",
    "Samoyed",
]

# ── 4. 학습 하이퍼파라미터 ─────────────────────────────────
# 모델을 갈아 끼우는 스위치
MODEL_NAME = "cnn"
BATCH_SIZE = 32
LEARNING_RATE = 0.001
WEIGHT_DECAY = 0
NUM_EPOCHS = 20
SEED = 0

# 실행
# python -c "from src import config; print(config.DEVICE, config.MODEL_NAME, config.WEIGHT_DECAY)"
