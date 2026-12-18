"""여러 모델이 함께 쓰는 부품(블록)을 모아 둔 파일."""

from torch import nn


def conv_block(in_channels: int, out_channels: int) -> nn.Sequential:
    """Conv2d → BatchNorm2d → ReLU → MaxPool2d (노트북 3. 모델)"""
    # TODO
    ...


def vgg_block(in_channels: int, out_channels: int, num_convs: int) -> nn.Sequential:
    """(Conv2d → BatchNorm2d → ReLU) × num_convs → MaxPool2d (노트북 VGG 추가)"""
    # TODO
    ...
