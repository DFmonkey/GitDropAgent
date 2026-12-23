import os
import sys
import torch


def main() -> None:
    print(f"Python version : {sys.version.split()[0]}")
    print(f"PyTorch version: {torch.__version__}")
    print(f"Built with CUDA: {torch.version.cuda}")
    print(f"CUDA_VISIBLE_DEVICES: {os.environ.get('CUDA_VISIBLE_DEVICES', '(not set)')}")

    cuda_available = torch.cuda.is_available()
    print(f"CUDA available : {cuda_available}")

    if not cuda_available:
        print("CUDA 장치를 사용할 수 없습니다. 드라이버, PyTorch CUDA 빌드, 또는 환경 변수를 확인하세요.")
        return d
#device
    device_count = torch.cuda.device_count()
    current_idx = torch.cuda.current_device()
    print(f"Device count   : {device_count}")
    print(f"Current index  : {current_idx}")

    for idx in range(device_count):
        props = torch.cuda.get_device_properties(idx)
        total_gb = props.total_memory / (1024**3)
        print(
            f"  [cuda:{idx}] {props.name} | "
            f"Compute Capability {props.major}.{props.minor} | "
            f"VRAM {total_gb:.2f} GB"
        )

    # 간단한 텐서 연산 및 디바이스 이동 테스트
    device = torch.device(f"cuda:{current_idx}")
    x = torch.ones((2, 3), device=device)
    y = x * 2
    assert y.device == device
    print(f"Tensor check   : OK (allocated on {y.device}, sum={y.sum().item():.1f})")
##

if __name__ == "__main__":
    main()