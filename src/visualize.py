"""그림만 그리는 파일. 계산은 하지 않고, 받은 값을 그리기만 합니다."""

from pathlib import Path


def plot_samples(dataset, class_names: list[str], save_path: Path | None = None) -> None:
    """품종마다 사진 한 장씩 그리기. (노트북 2. 데이터 준비의 그림 셀)"""
    # TODO
    ...


def plot_history(history: dict[str, list[float]], save_path: Path | None = None) -> None:
    """학습 곡선: 왼쪽 train/val loss, 오른쪽 accuracy. (노트북 6. 학습 곡선)"""
    # TODO
    ...


def plot_wrong_pairs(wrong: list, class_names: list[str], save_path: Path | None = None) -> None:
    """가장 많이 틀린 (정답 → 예측) 쌍의 사진 그리기. (노트북 7. 오답 그림 셀)"""
    # TODO
    ...
