#!/usr/bin/env python3
"""The Funniest 2030 Prediction in One Line - make.fun entry.

Writes one funny, realistic one-line prediction about 2030 to
/output/entry.txt, and prints it too.
"""

PREDICTION = "By 2030, I'll have eight AI agents doing my job, my laundry, and my taxes — and I'll still be approving everything from the couch."


def main():
    print(PREDICTION)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
