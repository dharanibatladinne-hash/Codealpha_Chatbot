import subprocess
import sys

print("Testing chatbot.py...")

try:
    subprocess.run([sys.executable, "chatbot.py"], check=True)
    print("Test Passed: chatbot.py runs successfully.")
except Exception as e:
    print("Test Failed!")
    print(e)