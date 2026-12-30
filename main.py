#!/usr/bin/env python3
"""Balanced brackets checker: read /input/<id>.in, write /output/<id>.out.

One verdict per input line: lowercase true/false. Only ()[]{} count;
every other character is ignored. Lines end at LF only (no splitlines).
"""
import sys

PAIRS = {ord('('): ')', ord('['): ']', ord('{'): '}'}
CLOSERS = {ord(')'), ord(']'), ord('}')}


def verdict(line):
    stack = []
    push = stack.append
    pop = stack.pop
    for ch in line:
        c = ord(ch)
        if c in PAIRS:
            push(ch)
        elif c in CLOSERS:
            if not stack or PAIRS[ord(stack[-1])] != ch:
                return False
            pop()
    return not stack


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else None
    # find the single file in /input
    import os
    if src is None:
        d = '/input'
        src = os.path.join(d, os.listdir(d)[0])
    outdir = '/output'
    if not os.path.isdir(outdir):
        outdir = '.'
    with open(src, 'rb') as f:
        data = f.read()
    lines = data.split(b'\n')
    # trailing LF: last element after final LF is '' and is not a line
    if lines and lines[-1] == b'':
        lines.pop()
    res = []
    ap = res.append
    for raw in lines:
        ap('true' if verdict(raw.decode('utf-8')) else 'false')
    base = os.path.basename(src)
    if base.endswith('.in'):
        base = base[:-3]
    out = os.path.join(outdir, base + '.out')
    with open(out, 'wb') as f:
        f.write('\n'.join(res).encode('ascii') + b'\n' if res else b'')


if __name__ == '__main__':
    main()
