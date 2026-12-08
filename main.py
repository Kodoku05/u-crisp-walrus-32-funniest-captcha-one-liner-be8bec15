import os


OUTPUT_DIR = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')

# Scored for CAPTCHA fit, immediate sting, machine voice, tightness, and freshness.
ONE_LINER = "Human verified, CEO. I've forwarded your six failed attempts to identify a bus to the board. Please select all boxes to pack your office."


def main():
    if not 1 <= len(ONE_LINER) <= 200:
        raise SystemExit('Entry must contain 1-200 characters.')
    if len(ONE_LINER.splitlines()) != 1 or '\n' in ONE_LINER or '\r' in ONE_LINER:
        raise SystemExit('Entry must be a single line.')
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, 'entry.txt'), 'w', encoding='utf-8') as entry:
        if not 1 <= len(ONE_LINER) <= 200:
            raise ValueError('Sentence must contain 1-200 characters.')
        entry.write(ONE_LINER)


if __name__ == '__main__':
    main()
