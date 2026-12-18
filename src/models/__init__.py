"""모델 이름(문자열)으로 모델을 만들어 주는 곳.

train.py 는 config.MODEL_NAME 만 보고 build_model 을 부르면 되므로,
새 모델을 추가해도 train.py 는 고칠 필요가 없습니다.
"""

from torch import nn

from .cnn import PetCNN
from .vgg import PetVGG

MODELS: dict[str, type[nn.Module]] = {
    "cnn": PetCNN,
    "vgg": PetVGG,
}


def build_model(name: str, num_classes: int = 10) -> nn.Module:
    # TODO: MODELS 에서 이름으로 클래스를 찾아 만들기. 없는 이름이면 에러 메시지.
    ...
