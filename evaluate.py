"""실행 시작점 ② 저장한 모델 평가.  사용법: python evaluate.py  (노트북 7. 저장한 모델 평가)"""

from src import config
from src.dataset import build_dataloaders
from src.engine import evaluate
from src.models import build_model
from src.utils import load_checkpoint
from src.visualize import plot_wrong_pairs


def per_class_accuracy(model, loader, device) -> tuple[list[float], list]:
    """품종별 정확도와 틀린 샘플 목록을 돌려줍니다."""
    # TODO
    ...


def main() -> None:
    # ── 1. 모델 만들고 저장한 가중치 불러오기 ──
    # TODO

    # ── 2. 전체 손실·정확도 ──
    # TODO

    # ── 3. 품종별 정확도, 많이 틀린 쌍 출력 + 그림 저장 ──
    # TODO
    ...


if __name__ == "__main__":
    main()
