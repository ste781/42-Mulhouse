import sys


class Nothing_coming(Exception):
    pass


def main() -> str:
    print("=== Player Score Analytics ===")
    result = []
    i = 1
    trigger = 0
    try:
        while i < len(sys.argv):
            try:
                result.append(int(sys.argv[i]))
            except ValueError:
                print(f"Invalid parameter: '{sys.argv[i]}'")
                trigger = 1
            i += 1
        if not result or trigger == 1:
            raise Nothing_coming(
                "No scores provided. Usage: python3 "
                "ftscore_analytics.py <score1> <score2> ..."
            )
        return ""
    except Nothing_coming:
        return (
                "No scores provided. Usage: python3 "
                "ftscore_analytics.py <score1> <score2> ..."
        )
    finally:
        if result:
            print(f"Scores processed: {result}")
            print(f"Total players: {len(result)}")
            print(f"Total score: {sum(result)}")
            print(f"Average score: {sum(result) / len(result)}")
            print(f"High score: {max(result)}")
            print(f"Low score: {min(result)}")
            print(f"Score range: {max(result) - min(result)}")


if __name__ == "__main__":
    print(main())
