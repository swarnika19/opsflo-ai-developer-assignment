"""Menu launcher for both tasks."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent
T1, T4 = ROOT / "task-1-maintenance-agent", ROOT / "task-4-rag-assistant"
MENU = {"1": (T1, ["main.py"]), "2": (T1, ["main.py", "--demo"]),
        "3": (T4, ["main.py"]), "4": (T4, ["main.py", "--demo"]),
        "5": (T1, ["test_task1.py"])}

while True:
    print("\n1 Maintenance agent   2 Agent demo\n3 RAG assistant       4 RAG demo"
          "\n5 Run tests           0 Exit")
    choice = input("Choose: ").strip()
    if choice == "0":
        break
    if choice in MENU:
        folder, args = MENU[choice]
        subprocess.run([sys.executable, *args], cwd=folder)
