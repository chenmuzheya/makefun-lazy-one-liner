import os

def main():
    """Write the entry as a single line of text to /output/entry.txt."""
    joke = "I finally made a to-do list, then rewarded myself with a nap for all the hard work of writing it down."
    assert "\n" not in joke, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(joke)

if __name__ == "__main__":
    main()
