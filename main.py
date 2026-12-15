"""One-line entry for make.fun: Bitcoin Next Friday: One Number, One Reason."""
import os

LINE = '$41,850 next Friday: $646M in liquidations flushed the leverage, but a 106 dollar index and spot outflows mean every bounce gets sold into the $43.6k shelf.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
