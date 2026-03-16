from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader
from torchvision import datasets, transforms


class SmallMnistCnn(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.conv1 = nn.Conv2d(1, 8, kernel_size=3, padding=1)
        self.conv2 = nn.Conv2d(8, 16, kernel_size=3, padding=1)
        self.relu = nn.ReLU()
        self.pool = nn.MaxPool2d(2)
        self.classifier = nn.Linear(16 * 7 * 7, 10)

    def forward(self, inputs: torch.Tensor) -> torch.Tensor:
        outputs = self.pool(self.relu(self.conv1(inputs)))
        outputs = self.pool(self.relu(self.conv2(outputs)))
        outputs = outputs.view(outputs.size(0), -1)
        return self.classifier(outputs)


def choose_device() -> torch.device:
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")


def evaluate(model: nn.Module, dataloader: DataLoader, device: torch.device) -> float:
    model.eval()
    correct = 0
    total = 0

    with torch.no_grad():
        for images, labels in dataloader:
            logits = model(images.to(device))
            predictions = torch.argmax(logits, dim=1)
            correct += (predictions.cpu() == labels).sum().item()
            total += labels.size(0)

    return correct / max(total, 1)


def export_weights(model: SmallMnistCnn, output_path: Path) -> None:
    state_dict = model.state_dict()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    np.savez(
        output_path,
        conv1_weight=state_dict["conv1.weight"].cpu().numpy().astype(np.float32),
        conv1_bias=state_dict["conv1.bias"].cpu().numpy().astype(np.float32),
        conv2_weight=state_dict["conv2.weight"].cpu().numpy().astype(np.float32),
        conv2_bias=state_dict["conv2.bias"].cpu().numpy().astype(np.float32),
        fc_weight=state_dict["classifier.weight"].cpu().numpy().astype(np.float32),
        fc_bias=state_dict["classifier.bias"].cpu().numpy().astype(np.float32),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Train a small CNN on MNIST and export NumPy weights.")
    parser.add_argument("--data-dir", default=".cache/mnist", help="Directory used to cache MNIST.")
    parser.add_argument("--output", default="model/mnist_cnn_weights.npz", help="Output path for the exported weights.")
    parser.add_argument("--epochs", type=int, default=2, help="Number of local training epochs.")
    parser.add_argument("--batch-size", type=int, default=128, help="Mini-batch size used for training.")
    parser.add_argument("--learning-rate", type=float, default=0.001, help="Optimizer learning rate.")
    parser.add_argument("--seed", type=int, default=7, help="Random seed for reproducibility.")
    args = parser.parse_args()

    torch.manual_seed(args.seed)
    np.random.seed(args.seed)

    device = choose_device()
    transform = transforms.ToTensor()
    train_dataset = datasets.MNIST(root=args.data_dir, train=True, download=True, transform=transform)
    test_dataset = datasets.MNIST(root=args.data_dir, train=False, download=True, transform=transform)

    train_loader = DataLoader(train_dataset, batch_size=args.batch_size, shuffle=True)
    test_loader = DataLoader(test_dataset, batch_size=args.batch_size, shuffle=False)

    model = SmallMnistCnn().to(device)
    optimizer = torch.optim.Adam(model.parameters(), lr=args.learning_rate)
    criterion = nn.CrossEntropyLoss()

    for epoch in range(args.epochs):
        model.train()
        running_loss = 0.0

        for images, labels in train_loader:
            images = images.to(device)
            labels = labels.to(device)

            optimizer.zero_grad(set_to_none=True)
            logits = model(images)
            loss = criterion(logits, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * labels.size(0)

        average_loss = running_loss / len(train_dataset)
        accuracy = evaluate(model, test_loader, device)
        print(f"Epoch {epoch + 1}/{args.epochs} - loss: {average_loss:.4f} - test accuracy: {accuracy:.4f}")

    export_weights(model.cpu(), Path(args.output))
    print(f"Exported weights to {args.output}")


if __name__ == "__main__":
    main()

