"""Download YOLO weights and export them to ONNX in the repository's tmp directory."""

import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "tmp",
        help="Directory for downloaded weights and ONNX exports",
    )
    parser.add_argument(
        "--imgsz", type=int, default=640, help="Export image size (default: 640)"
    )
    args = parser.parse_args()

    try:
        from ultralytics import YOLO
    except ModuleNotFoundError as exc:
        if exc.name != "ultralytics":
            raise
        raise SystemExit(
            "Ultralytics is required. Install it with: python -m pip install ultralytics"
        ) from exc

    output_dir = args.output_dir.resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    for version in ("yolov5", "yolov8"):
        for size in ("n", "s"):
            name = f"{version}{size}"
            weights_path = output_dir / f"{name}.pt"
            print(f"Exporting {name} to {output_dir}...")

            model = YOLO(str(weights_path))
            exported_path = model.export(format="onnx", imgsz=args.imgsz)
            print(f"Saved {exported_path}")

    print(f"YOLO weights and ONNX models saved in: {output_dir}")


if __name__ == "__main__":
    main()
