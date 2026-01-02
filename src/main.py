"""Entry point for the Todo application."""

from .cli.menu import run_menu


def main() -> None:
    """Run the Todo application."""
    run_menu()


if __name__ == "__main__":
    main()
