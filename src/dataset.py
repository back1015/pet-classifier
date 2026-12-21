"""데이터를 불러와서 DataLoader 로 만들어 주는 파일. (노트북 2. 데이터 준비)"""

from torch.utils.data import DataLoader, Dataset
from torchvision import datasets, transforms

from src.config import BATCH_SIZE, IMAGE_MEAN, IMAGE_SIZE, IMAGE_STD, TARGET_CLASSES


# ── 1. 이미지 변환 ────────────────────────────────────────
def build_transform() -> transforms.Compose:
    """Resize → ToTensor → Normalize 묶음을 돌려줍니다."""
    transform = transforms.Compose(
        [
            transforms.Resize(IMAGE_SIZE),
            transforms.ToTensor(),
            transforms.Normalize(mean=IMAGE_MEAN, std=IMAGE_STD),
        ]
    )
    return transform


# ── 2. 고른 품종만 꺼내는 Dataset ─────────────────────────
class PetSubset(Dataset):
    """원본 데이터에서 고른 품종만 꺼내고, 라벨을 0 ~ 9 로 다시 매깁니다."""

    def __init__(self, base: datasets.OxfordIIITPet, class_names: list[str]) -> None:
        self.base = base
        # 원래 라벨을 0부터 시작하는 새 라벨로 바꾸는 표
        new_label = {base.class_to_idx[name]: i for i, name in enumerate(class_names)}
        # 고른 품종에 속하는 사진의 위치와 새 라벨
        self.indices = []
        self.labels = []
        for i, label in enumerate(base._labels):
            if label in new_label:
                self.indices.append(i)
                self.labels.append(new_label[label])

    def __len__(self) -> int:
        return len(self.indices)

    def __getitem__(self, idx: int):
        image, _ = self.base[self.indices[idx]]
        return image, self.labels[idx]


# ── 3. DataLoader 만들기 ─────────────────────────────────
def build_dataloaders() -> tuple[DataLoader, DataLoader]:
    """학습용, 테스트용 DataLoader 를 돌려줍니다. 학습용만 shuffle."""
    transform = build_transform()

    full_train_set = datasets.OxfordIIITPet(
        root="./data", split="trainval", download=True, transform=transform
    )
    full_test_set = datasets.OxfordIIITPet(
        root="./data", split="test", download=True, transform=transform
    )

    train_set = PetSubset(full_train_set, TARGET_CLASSES)
    test_set = PetSubset(full_test_set, TARGET_CLASSES)

    train_loader = DataLoader(dataset=train_set, batch_size=BATCH_SIZE, shuffle=True)
    test_loader = DataLoader(dataset=test_set, batch_size=BATCH_SIZE, shuffle=False)

    return train_loader, test_loader


# TODO 확인용 차후에 지울걸
if __name__ == "__main__":
    train_loader, test_loader = build_dataloaders()
    print(f"학습 데이터: {len(train_loader)}장")
    print(f"테스트 데이터: {len(test_loader)}장")
    images, labels = next(iter(train_loader))
    print("images:", images.shape)  # torch.Size([32, 3, 128, 128])
    print("labels:", labels[:8])
