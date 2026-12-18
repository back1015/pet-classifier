"""어느 파일에서나 쓰는 작은 도우미 함수들."""

from pathlib import Path

from torch import nn


def set_seed(seed: int) -> None:
    """결과를 매번 같게 만들기 위해 난수 시드를 고정합니다. (노트북 torch.manual_seed(0))"""
    # TODO
    ...


def save_checkpoint(model: nn.Module, path: Path) -> None:
    """모델 가중치(state_dict)를 파일로 저장합니다."""
    # TODO
    ...


def load_checkpoint(model: nn.Module, path: Path) -> nn.Module:
    """저장한 가중치를 모델에 넣어서 돌려줍니다."""
    # TODO
    ...


def save_history(history: dict[str, list[float]], path: Path) -> None:
    """에폭별 손실·정확도 기록을 json 으로 저장합니다. (학습이 끝나도 그래프를 다시 그릴 수 있게)"""
    # TODO
    ...
