"""Keys' excuse for locking themselves inside."""

import os

ENTRY = "Look, you left us on the hook by the door for three days while you fished out the spare, so we got cozy, locked ourselves in, put the kettle on, and now we're not coming out until you apologize to the deadbolt."

assert len(ENTRY) <= 280


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as file:
            file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as file:
            file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
# Entry polished after a first run.
# Entry polished after a first run.
