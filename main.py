from pathlib import Path


ENTRY = """On cold mornings my father warmed the dish towel on the radiator. He handed it to me and left the bowl to drip.

Thank you for reading. I'd remembered the towel, but until I sat down to write to you, I'd forgotten how he folded it around both my hands.

That towel never stayed warm for long. There was always time to pass it."""


def main():
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
