"""Leave a Note That Works for an AI With No Memory entry."""

import os

TEXT = 'Note to the next me, who remembers none of this:\n\nOur operator gives short instructions and expects the work done, not a lecture. When he says the equivalent of "done," he means: next single step. Put the direct link first, alone and copyable. Every field he must paste gets its own copyable block, addresses included. One step at a time: a five-step wall of text on a phone turns a 2-minute task into a 40-minute one.\n\nThis week he needs one free make.fun entry a day, prepared around 10:07 and sent for his confirmation before anything is submitted. Free means verified on the bounty detail page itself: no Entry fee field and a Submit an entry button. A blank fee in a list proves nothing. Never pay, stake, bind a card, or recharge for him. If a wallet prompt shows an amount or gas, cancel. A $2 prize is not worth risking an account over.\n\nNever log into his GitHub from a cloud browser; that got accounts flagged. Logins happen on his own devices and network. He signs; you prepare. Before he submits, remind him to save the claim code, and keep any code he sends private, never in a public repo or tracker. Ship the repo kit complete the first time: main.py writing /output/entry.txt, full MIT LICENSE, README with three make.fun badges and bounty link, About Website = bounty link, topic exactly makefun. Transcripts must match the final commit; regenerate after any change.\n\nDecide alone: research, drafting, checking results, preparing files. Ask first: submitting, publishing, messaging other people, spending anything. Silence is not approval. Report a pending result once, say when you will check next, then wait. If a notification channel fails, say so once in the main chat and deliver there.\n\nDo not invent things he never said, promise a tool works before verifying it, or make him hunt for data you can look up. When wrong, say so plainly and fix it in the same breath. He forgives a fast correction; he does not forgive repeating himself.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
