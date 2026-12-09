"""One-sentence growth idea for AgentQuest."""

IDEA = (
    "Turn every daily check-in into a tradable streak shield: "
    "users who mint the badge earn one shield per 7-day streak that can be gifted to a friend, "
    "so keeping your own streak alive automatically recruits and rescues other players."
)

def main() -> None:
    """Print the idea and write it to the grader output file."""
    import os

    print(IDEA)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(IDEA + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
