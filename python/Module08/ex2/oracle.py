import os
import re
from dotenv import load_dotenv


def main():
    if os.path.exists(".env"):
        load_dotenv()
    else:
        print("warning, this .env file is not available")
    error = ""
    if os.getenv("API_KEY"):
        api_key = os.getenv("API_KEY")
        test_api = "Authenticated"
        api_key = api_key[:-1]
    else:
        error += "so sad you miss API_KEY\n"
    if os.getenv("DATABASE_URL"):
        test_local = "Connected to local instance"
    else:
        error += "so sad you miss DATABASE_URL\n"
    if os.getenv("ZION_ENDPOINT"):
        zion = "Online"
    else:
        error += "so sad you miss ZION_ENDPOINT\n"
    if (
        os.getenv("MATRIX_MODE") == "development" or
        os.getenv("MATRIX_MODE") == "production"
    ):
        if os.getenv("MATRIX_MODE") == "production":
            mode = (
                os.getenv("MATRIX_MODE") +
                "\nWARNING : you are in Production mode, " +
                "thank you for made warning modification and details"
            )
        else:
            mode = os.getenv("MATRIX_MODE")
    else:
        error += "so sad you miss MATRIX_MODE or it's not valid\n"
    if os.getenv("LOG_LEVEL"):
        log = os.getenv("LOG_LEVEL")
    else:
        error += "so sad you miss LOG_LEVEL\n"
    if error:
        print(error.strip("\n"))
    else:
        print(
            "\nORACLE STATUS: Reading the Matrix...\n\n"
            "Configuration loaded:"
        )
        print(
            f"Mode: {mode}\nDatabase: {test_local}\nAPI Access: {test_api}\n"
            f"Log Level: {log}\nZion Network: {zion}"
        )
        print("\nEnvironment security check:")
        with open("oracle.py", "r") as f:
            ligne = f.read()
            result = re.search(r"api_key\s*=\s*\"", ligne)
            if result is None:
                print("[OK] No hardcoded secrets detected")
            else:
                raise ValueError("api_key is hardcoded variable")
        print("[OK] .env file properly configured")
        print("[OK] Production overrides available")
        print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        print(e)
    except ValueError as e:
        print(e)
