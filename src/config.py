"""프로젝트 전체에서 쓰는 설정값을 한곳에 모아 둔 파일.

노트북에서 셀 여기저기에 흩어져 있던 숫자(배치 크기, 학습률 등)를 모읍니다.
실험할 때는 이 파일만 고치면 됩니다.
"""

from pathlib import Path

import torch

# ── 1. 경로 ──────────────────────────────────────────────
# TODO: 프로젝트 루트, 데이터 폴더, checkpoints 폴더, outputs 폴더 경로를 Path 로 정하세요.
#       힌트: Path(__file__).resolve().parent.parent 가 pet_classifier 폴더예요.

# ── 2. 장치 ──────────────────────────────────────────────
# TODO: cuda 가 되면 cuda, 아니면 cpu (노트북 1. 환경 준비 셀)

# ── 3. 데이터 설정 ────────────────────────────────────────
# TODO: IMAGE_SIZE, 정규화 MEAN / STD, 고른 품종 10개 TARGET_CLASSES (노트북 2. 데이터 준비)

# ── 4. 학습 하이퍼파라미터 ─────────────────────────────────
# TODO: MODEL_NAME("cnn" 또는 "vgg"), BATCH_SIZE, LEARNING_RATE, WEIGHT_DECAY, NUM_EPOCHS, SEED
