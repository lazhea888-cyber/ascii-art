#!/usr/bin/env python3
"""ASCII Art Generator — block letters, colors, glitch mode."""

import sys
import time
import random
import os
import argparse

# ANSI color codes
COLORS = {
    "red":     "\033[91m",
    "green":   "\033[92m",
    "yellow":  "\033[93m",
    "blue":    "\033[94m",
    "magenta": "\033[95m",
    "cyan":    "\033[96m",
    "white":   "\033[97m",
    "reset":   "\033[0m",
    "bold":    "\033[1m",
}

THEMES = {
    "fire":    ["red", "yellow", "white"],
    "ocean":   ["blue", "cyan", "white"],
    "matrix":  ["green", "white"],
    "galaxy":  ["magenta", "blue", "cyan"],
    "sunset":  ["red", "magenta", "yellow"],
    "random":  list(COLORS.keys())[:-2],  # exclude reset and bold
}

GLITCH_CHARS = "!@#$%^&*<>?/\\|~`░▒▓"

# 5-row block font (each char is 5 rows of strings)
FONT = {
    'A': ["▄▀█", "█▀█", "▀ ▀"],
    'B': ["█▄▄", "█▄▄", "▀▀▀"],  # placeholder approach — use full 5-line below
    ' ': ["   ", "   ", "   "],
}

# Full 5-line block font
LETTERS = {
    'A': ["  ▄  ", " █ █ ", "█████", "█   █", "█   █"],
    'B': ["████ ", "█   █", "████ ", "█   █", "████ "],
    'C': [" ████", "█    ", "█    ", "█    ", " ████"],
    'D': ["████ ", "█   █", "█   █", "█   █", "████ "],
    'E': ["█████", "█    ", "████ ", "█    ", "█████"],
    'F': ["█████", "█    ", "████ ", "█    ", "█    "],
    'G': [" ████", "█    ", "█  ██", "█   █", " ███ "],
    'H': ["█   █", "█   █", "█████", "█   █", "█   █"],
    'I': ["█████", "  █  ", "  █  ", "  █  ", "█████"],
    'J': ["  ███", "    █", "    █", "█   █", " ███ "],
    'K': ["█   █", "█  █ ", "███  ", "█  █ ", "█   █"],
    'L': ["█    ", "█    ", "█    ", "█    ", "█████"],
    'M': ["█   █", "██ ██", "█ █ █", "█   █", "█   █"],
    'N': ["█   █", "██  █", "█ █ █", "█  ██", "█   █"],
    'O': [" ███ ", "█   █", "█   █", "█   █", " ███ "],
    'P': ["████ ", "█   █", "████ ", "█    ", "█    "],
    'Q': [" ███ ", "█   █", "█   █", "█  ██", " ████"],
    'R': ["████ ", "█   █", "████ ", "█  █ ", "█   █"],
    'S': [" ████", "█    ", " ███ ", "    █", "████ "],
    'T': ["█████", "  █  ", "  █  ", "  █  ", "  █  "],
    'U': ["█   █", "█   █", "█   █", "█   █", " ███ "],
    'V': ["█   █", "█   █", "█   █", " █ █ ", "  █  "],
    'W': ["█   █", "█   █", "█ █ █", "██ ██", "█   █"],
    'X': ["█   █", " █ █ ", "  █  ", " █ █ ", "█   █"],
    'Y': ["█   █", " █ █ ", "  █  ", "  █  ", "  █  "],
    'Z': ["█████", "   █ ", "  █  ", " █   ", "█████"],
    '0': [" ███ ", "█  ██", "█ █ █", "██  █", " ███ "],
    '1': [" ██  ", "  █  ", "  █  ", "  █  ", "█████"],
    '2': [" ███ ", "█   █", "  ██ ", " █   ", "█████"],
    '3': ["████ ", "    █", " ███ ", "    █", "████ "],
    '4': ["█   █", "█   █", "█████", "    █", "    █"],
    '5': ["█████", "█    ", "████ ", "    █", "████ "],
    '6': [" ███ ", "█    ", "████ ", "█   █", " ███ "],
    '7': ["█████", "    █", "   █ ", "  █  ", "  █  "],
    '8': [" ███ ", "█   █", " ███ ", "█   █", " ███ "],
    '9': [" ███ ", "█   █", " ████", "    █", " ███ "],
    '!': ["  █  ", "  █  ", "  █  ", "     ", "  █  "],
    '?': [" ███ ", "█   █", "   █ ", "     ", "  █  "],
    '.': ["     ", "     ", "     ", "     ", "  █  "],
    ',': ["     ", "     ", "     ", "  █  ", " █   "],
    '-': ["     ", "     ", "█████", "     ", "     "],
    '+': ["     ", "  █  ", "█████", "  █  ", "     "],
    ' ': ["     ", "     ", "     ", "     ", "     "],
    ':': ["     ", "  █  ", "     ", "  █  ", "     "],
}


def colorize(text, color):
    return COLORS.get(color, "") + text + COLORS["reset"]


def render_text(text, theme="matrix", glitch=False, glitch_intensity=0.05):
    text = text.upper()
    rows = ["", "", "", "", ""]

    for ch in text:
        char_rows = LETTERS.get(ch, LETTERS[' '])
        for i, row in enumerate(char_rows):
            if glitch and random.random() < glitch_intensity:
                row = ''.join(
                    random.choice(GLITCH_CHARS) if random.random() < glitch_intensity * 3 else c
                    for c in row
                )
            rows[i] += row + " "

    colors = THEMES.get(theme, THEMES["matrix"])
    result = []
    for i, row in enumerate(rows):
        color = colors[i % len(colors)]
        result.append(colorize(row, color))

    return "\n".join(result)


def animate_glitch(text, theme, duration=3.0, fps=12):
    end = time.time() + duration
    frame = 0
    hide_cursor()
    try:
        while time.time() < end:
            rendered = render_text(text, theme, glitch=True,
                                   glitch_intensity=0.08 + 0.04 * (frame % 5))
            lines = rendered.split("\n")
            # Move up if not first frame
            if frame > 0:
                sys.stdout.write(f"\033[{len(lines)}A")
            for line in lines:
                sys.stdout.write("\r" + line + "\033[K\n")
            sys.stdout.flush()
            time.sleep(1 / fps)
            frame += 1
        # Final clean render
        sys.stdout.write(f"\033[{len(rendered.split(chr(10)))}A")
        clean = render_text(text, theme, glitch=False)
        for line in clean.split("\n"):
            sys.stdout.write("\r" + line + "\033[K\n")
        sys.stdout.flush()
    finally:
        show_cursor()


def hide_cursor():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()


def show_cursor():
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


def interactive_mode():
    print(colorize("  ╔══════════════════════════════╗", "cyan"))
    print(colorize("  ║    ASCII ART GENERATOR  ✦    ║", "cyan"))
    print(colorize("  ╚══════════════════════════════╝", "cyan"))
    print()
    print(f"  Themes: {colorize(', '.join(THEMES.keys()), 'yellow')}")
    print(f"  Commands: {colorize('quit', 'red')} to exit, {colorize('glitch', 'magenta')} to toggle glitch mode")
    print()

    current_theme = "matrix"
    glitch_mode = False

    while True:
        try:
            prompt = colorize("  > ", "cyan")
            user_input = input(prompt).strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not user_input:
            continue

        if user_input.lower() == "quit":
            print(colorize("  bye!", "yellow"))
            break

        if user_input.lower() == "glitch":
            glitch_mode = not glitch_mode
            state = colorize("ON", "green") if glitch_mode else colorize("OFF", "red")
            print(f"  Glitch mode: {state}\n")
            continue

        if user_input.lower().startswith("theme "):
            name = user_input.split(None, 1)[1].lower()
            if name in THEMES:
                current_theme = name
                print(f"  Theme set to {colorize(name, 'yellow')}\n")
            else:
                print(f"  Unknown theme. Try: {', '.join(THEMES.keys())}\n")
            continue

        print()
        if glitch_mode:
            animate_glitch(user_input, current_theme, duration=2.5)
        else:
            print(render_text(user_input, current_theme))
        print()


def main():
    parser = argparse.ArgumentParser(description="ASCII Art Generator")
    parser.add_argument("text", nargs="*", help="Text to render (omit for interactive mode)")
    parser.add_argument("--theme", default="matrix", choices=list(THEMES.keys()),
                        help="Color theme (default: matrix)")
    parser.add_argument("--glitch", action="store_true", help="Animate with glitch effect")
    args = parser.parse_args()

    if args.text:
        text = " ".join(args.text)
        if args.glitch:
            animate_glitch(text, args.theme)
        else:
            print(render_text(text, args.theme))
    else:
        interactive_mode()


if __name__ == "__main__":
    main()
