import subprocess
import sys

def run_hot_mail():
    subprocess.run([sys.executable, "hot_mail.py"])

def run_hot_autogrn():
    subprocess.run([sys.executable, "hot_autogrn.py"])

if __name__ == "__main__":
    import os
    task = os.environ.get("TASK", "mail")  # default = mail
    if task == "mail":
        run_hot_mail()
    elif task == "autogrn":
        run_hot_autogrn()
    else:
        print("Unknown TASK. Use 'mail' or 'autogrn'.")
