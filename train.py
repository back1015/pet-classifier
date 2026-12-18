"""실행 시작점 ① 학습.  사용법: python train.py  (노트북 5. 학습)"""

from src import config
from src.dataset import build_dataloaders
from src.engine import evaluate, train_one_epoch
from src.models import build_model
from src.utils import save_checkpoint, save_history, set_seed
from src.visualize import plot_history


def main() -> None:
    # ── 1. 준비: 시드 고정, 데이터, 모델, 손실 함수, 옵티마이저 ──
    # TODO

    # ── 2. 에폭 반복: 학습 → 평가 → 기록 → 최고 기록이면 저장 ──
    # TODO

    # ── 3. 마무리: 기록 저장, 학습 곡선 그림 저장 ──
    # TODO
    ...


# 윈도우에서는 이 줄이 없으면 DataLoader 가 파일을 다시 실행하면서 오류가 날 수 있어요.
if __name__ == "__main__":
    main()
