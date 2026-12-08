import os
import site

if __name__ == "__main__":
    try:
        env = os.getenv('VIRTUAL_ENV_PROMPT')
        if env:
            env = env.replace("(", "").replace(")", "")
            in_env = True
    except Exception:
        env = "None detected"
        in_env = False
    finally:
        print()
        print("MATRIS STATUS: Welcome to the construct\n")
        print(f"Current python:", os.getenv('_'))
        print("Virtual Environment:", env)
        if in_env:
            print("Environment Path:", os.getenv('VIRTUAL_ENV'))
            print("\nSUCCESS: You're in an isolated environnement!\nSafe to install packages without affecting the global system.\n")
            print("Package installation path:")
            print(site.getsitepackages()[0])
        else:
            print("WARNING: you are in the global environment!\nThe machines can see everything you install.\n")
            print("To enter the construct, run:")
            print("python -m venv matrix_env")
            print("source matrix_env/bin/activate # On Unix")
            print("matrix_env/Scripts/activate # On Windows")
            print("\nThen run program again.")
