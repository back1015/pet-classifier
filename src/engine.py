"""학습 1 에폭, 평가 1 번을 하는 함수. (노트북 4. 학습 함수)

노트북과 달라지는 점: 노트북은 바깥의 train_loader, device 를 그냥 썼지만,
여기서는 매개변수로 받습니다. 그래야 어느 파일에서 불러 써도 동작해요.
"""

import torch
from torch import nn
from torch.utils.data import DataLoader


def train_one_epoch(
    model: nn.Module,
    loader: DataLoader,
    loss_fn: nn.Module,
    optimizer: torch.optim.Optimizer,
    device: torch.device,
) -> float:
    """1 에폭 학습하고 평균 손실을 돌려줍니다."""
    # TODO: model.train() → 배치 반복 (forward → loss → backward → step → zero_grad)
    ...


def evaluate(
    model: nn.Module,
    loader: DataLoader,
    loss_fn: nn.Module,
    device: torch.device,
) -> tuple[float, float]:
    """(평균 손실, 정확도) 를 돌려줍니다."""
    # TODO: model.eval() + torch.no_grad() 안에서 손실과 맞힌 개수 세기
    ...
