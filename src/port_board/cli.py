"""CLI for ARA 2026: demo, board, grafico, serve, --version."""
import json, sys
from . import __version__
from .core import demo_text, grafico_svg, payload
from .server import serve

USAGE = "usage: ara2026 [demo|board <file.json>|grafico [path]|serve|--version] [--lang en|pt|es]"

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    if "--lang" in args:
        i = args.index("--lang")
        if i + 1 >= len(args) or args[i + 1] not in ("en", "pt", "es"):
            print(USAGE, file=sys.stderr); return 2
        del args[i:i + 2]
    cmd = args[0] if args else "demo"
    if cmd == "demo":
        print(demo_text()); return 0
    if cmd == "--version":
        print(f"ara2026 {__version__}"); return 0
    if cmd == "board":
        if len(args) < 2:
            print(USAGE, file=sys.stderr); return 2
        with open(args[1], encoding="utf-8") as fh:
            data = json.load(fh)
        print(json.dumps(payload(data.get("items", [])), indent=2)); return 0
    if cmd == "grafico":
        svg = grafico_svg()
        if len(args) > 1:
            with open(args[1], "w", encoding="utf-8", newline="\n") as fh:
                fh.write(svg)
        else:
            sys.stdout.write(svg)
        return 0
    if cmd == "serve":
        serve(); return 0
    print(USAGE, file=sys.stderr); return 2
