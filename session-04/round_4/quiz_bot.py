"""Quiz bot: ask the practice API five questions and print the answers.

Run it from the top folder of the repository:
    python session-04/round_4/quiz_bot.py
"""

from practice_api import ask
import logging
import time

logging.basicConfig(
    filename="session-04/round_4/bot.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)

QUESTIONS = [
    "What is a token?",
    "What is a context window?",
    "What does temperature change?",
    "What is a system prompt?",
    "What is a stack trace?",
]

for question in QUESTIONS:
    print(f"\nQ: {question}")

    for attempt in range(3):              # try up to 3 times
        start = time.time()
        try:
            answer = ask(question)
            print(f"A: {answer}")
            break                         # it worked, stop retrying

        except Exception as e:
            seconds = round(time.time() - start, 1)
            status = getattr(e, "status_code", None)
            logging.error(f"ask failed: question='{question}' status={status} seconds={seconds} error={e}")

            if status == 429:
                print("Rate limited, waiting 4 seconds...")
                time.sleep(4)             # wait, then try again
            else:
                print("Something went wrong (see logs/bot.log).")
                break                     # not a rate limit, so retrying won't help

    time.sleep(2) 
