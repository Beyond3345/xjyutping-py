"""Command line: python -m xjyutping [options] [text ...]"""
import argparse
import sys

from . import SCRIPTS, TONE_MARKS, Jyutping


def main() -> None:
    p = argparse.ArgumentParser(
        prog='python -m xjyutping',
        description='Cantonese Jyutping of Chinese text, one line per line.')
    p.add_argument('text', nargs='*', help='text to convert (default: standard input)')
    p.add_argument('--splitter', default=' ', help='between syllables (default: a space)')
    p.add_argument('--tone-marks', default='numbers',
                   choices=['numbers', 'none', *TONE_MARKS])
    p.add_argument('--lazy', action='store_true', help='lazy sounds (懶音)')
    p.add_argument('--lazy-all', action='store_const', const='all', dest='lazy',
                   help='lazy sounds, finals too')
    p.add_argument('--script', default='auto', choices=SCRIPTS)
    args = p.parse_args()
    # UTF-8 whatever the locale says (Windows pipes); utf-8-sig drops a BOM
    sys.stdout.reconfigure(encoding='utf-8')
    text = ' '.join(args.text) or sys.stdin.buffer.read().decode('utf-8-sig')
    j = Jyutping(lazy=args.lazy)
    tones = None if args.tone_marks == 'none' else args.tone_marks
    # each line takes the script of its paragraph, as the whole text would
    simplified = j._modes(text, args.script)
    start = 0
    for line in text.splitlines(True):
        print(j.get_jyutping(line.rstrip('\r\n'), args.splitter, tones,
                             script='simplified' if simplified[start] else 'traditional'))
        start += len(line)


if __name__ == '__main__':
    main()
