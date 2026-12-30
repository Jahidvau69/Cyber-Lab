import os
import subprocess
import shlex

def command_center():
    cwd = os.path.expanduser("~/CyberLab")

    while True:
        try:
            print("\033[1;92m")
            cmd = input(f"\nCyberLab [{cwd}] $ ").strip()
            print("\033[0m")

            if not cmd:
                continue

            if cmd.lower() in ("exit", "back"):
                return

            if cmd.lower() == "clear":
                os.system("clear")
                continue

            # Persistent directory navigation
            if cmd == "cd" or cmd.startswith("cd "):
                parts = shlex.split(cmd)
                target = parts[1] if len(parts) > 1 else "~"
                new_dir = os.path.abspath(
                    os.path.join(cwd, os.path.expanduser(target))
                )
                if os.path.isdir(new_dir):
                    cwd = new_dir
                else:
                    print("Directory not found:", new_dir)
                continue

            try:
                subprocess.run(cmd, shell=True, cwd=cwd)
            except KeyboardInterrupt:
                print("\nCommand interrupted.")

        except KeyboardInterrupt:
            print("\nType 'exit' to return to Dashboard.")

        except Exception as e:
            print("Error:", e)
