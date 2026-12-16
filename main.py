import os

ENTRY = "This gift contains confetti, cocoa, candlelight, carols, cozy socks, and permission to nap until January."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
