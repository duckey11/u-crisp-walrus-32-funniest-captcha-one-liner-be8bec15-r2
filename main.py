import os

ENTRY = "I took my own test to prove I was human, ticked 'I'm not a robot' in 0.2 seconds, and the next CAPTCHA flagged me for being too fast to be human."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
