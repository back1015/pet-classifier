"""데이터를 불러와서 DataLoader 로 만들어 주는 파일. (노트북 2. 데이터 준비)"""

from torch.utils.data import DataLoader, Dataset

# ── 1. 이미지 변환 ────────────────────────────────────────
def build_transform():
    """Resize → ToTensor → Normalize 묶음을 돌려줍니다."""
    # TODO: 노트북의 transforms.Compose 를 옮기세요. 값은 config 에서 가져오기.
    ...


# ── 2. 고른 품종만 꺼내는 Dataset ─────────────────────────
class PetSubset(Dataset):
    """원본 데이터에서 고른 품종만 꺼내고, 라벨을 0 ~ 9 로 다시 매깁니다."""

    def __init__(self, base: Dataset, class_names: list[str]) -> None:
        # TODO: 노트북의 PetSubset.__init__ 를 옮기세요.
        ...

    def __len__(self) -> int:
        # TODO
        ...

    def __getitem__(self, idx: int):
        # TODO
        ...


# ── 3. DataLoader 만들기 ─────────────────────────────────
def build_dataloaders() -> tuple[DataLoader, DataLoader]:
    """학습용, 테스트용 DataLoader 를 돌려줍니다. 학습용만 shuffle."""
    # TODO: OxfordIIITPet 내려받기 → PetSubset 으로 감싸기 → DataLoader 2개 만들기
    ...
