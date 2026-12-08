import os
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()
    assistant_name = os.getenv("ASSISTANT_NAME", "JARVIS")
    print(f"{assistant_name} online. Ready for Day 1!")


if __name__ == "__main__":
    main()
