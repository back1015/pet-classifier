"""블록 4개짜리 기본 CNN. (노트북 3. 모델의 PetCNN)"""

from torch import Tensor, nn

from .layers import conv_block


class PetCNN(nn.Module):
    def __init__(self, num_classes: int = 10) -> None:
        super().__init__()
        # TODO: self.features (conv_block 4개), self.classifier (Flatten → Linear → ... )
        ...

    def forward(self, x: Tensor) -> Tensor:
        # TODO
        ...
