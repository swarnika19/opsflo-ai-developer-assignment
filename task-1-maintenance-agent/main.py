import json
import sys
from datetime import datetime
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))
from common.llm import get_llm
from classifier import classify
from database import save, recent
from models import Complaint

DEMO = [
    "Motor wiring is damaged",
    "Conveyor belt is making noise",
    "Temperature sensor is not responding",
    "Machine has stopped due to overheating",
    "The motor is overheating and producing a burning smell",
    "Something is wrong with the machine",
]


def process(text, llm):
    text = text.strip()
    if not 3 <= len(text) <= 1000:
        raise ValueError("Complaint must be 3 to 1000 characters.")
    result, method = classify(text, llm)
    record = Complaint(complaint=text, method=method, **result.model_dump(),
                       created_at=datetime.now().isoformat(timespec="seconds"))
    return {"id": save(record), **record.model_dump()}


def main():
    llm = get_llm()
    print("Mode:", "Groq LLM" if llm else "offline rules (no API key)")
    if "--demo" in sys.argv:
        results = [process(t, llm) for t in DEMO]
        out = Path(__file__).parent / "outputs" / "sample_output.json"
        out.parent.mkdir(exist_ok=True)
        out.write_text(json.dumps(results, indent=2), encoding="utf-8")
        print(json.dumps(results, indent=2), f"\nSaved to {out}")
        return
    print("Type a complaint, 'list' to see stored records, or 'exit'.")
    while True:
        text = input("\nComplaint> ").strip()
        if text.lower() == "exit":
            break
        if text.lower() == "list":
            for row in recent():
                print(row)
            continue
        try:
            print(json.dumps(process(text, llm), indent=2))
        except ValueError as error:
            print(error)


if __name__ == "__main__":
    main()
