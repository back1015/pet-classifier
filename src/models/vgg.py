"""VGG 스타일 모델. (노트북 'VGG 모델로 해보자' 의 PetVGG)"""

from torch import Tensor, nn

from .layers import vgg_block


class PetVGG(nn.Module):
    def __init__(self, num_classes: int = 10) -> None:
        super().__init__()
        # TODO: self.features (vgg_block 5개), self.classifier
        ...

    def forward(self, x: Tensor) -> Tensor:
        # TODO
        ...
