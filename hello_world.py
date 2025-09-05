"""Tiny Hello World experiment.

Run:
    python gpu_probe.py

This file intentionally keeps things minimal for beginners.
"""

def main():
    print("Hello, world!")
    # Optional: ask the user for their name and greet them
    try:
        name = input("What's your name? (press Enter to skip) ").strip()
        if name:
            print(f"Nice to meet you, {name}!")
    except Exception:
        # If input isn't available (e.g., non-interactive), just exit
        pass
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
