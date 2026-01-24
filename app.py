from instagram import fetch_latest_reel
from ai import summarize_reel, generate_reply

def main():
    reel = fetch_latest_reel()
    if not reel:
        return

    summary = summarize_reel(reel)
    reply = generate_reply(summary)

    print("Summary:", summary)
    print("Sending reply:", reply)

if __name__ == "__main__":
    main()

def should_reply(summary):
    return len(summary) > 0
