"""Run the deterministic ideal and mixed-noise checks."""

import verify_ideal
import verify_mixed


def main():
    verify_ideal.main()
    verify_mixed.main()


if __name__ == "__main__":
    main()
