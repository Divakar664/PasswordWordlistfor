#!/usr/bin/env python3
"""
Password Strength Analyzer & Custom Wordlist Generator

This tool provides both CLI and GUI interfaces for:
1. Analyzing password strength using zxcvbn and entropy calculations
2. Generating custom wordlists for password testing

Usage:
    GUI Mode (default):
        python main.py
        python main.py --gui
    
    CLI Mode:
        python main.py --cli analyze --password "MyP@ssw0rd"
        python main.py --cli generate --names "john,jane" --output wordlist.txt
    
    For detailed CLI help:
        python main.py --cli --help
"""

import sys
import argparse


def main():
    parser = argparse.ArgumentParser(
        description='Password Strength Analyzer & Wordlist Generator',
        add_help=False
    )
    
    parser.add_argument('--gui', action='store_true', help='Launch GUI interface (default)')
    parser.add_argument('--cli', action='store_true', help='Use CLI interface')
    parser.add_argument('-h', '--help', action='store_true', help='Show this help message')
    
    args, remaining = parser.parse_known_args()
    
    if args.help and not args.cli:
        parser.print_help()
        print("\nFor CLI-specific help, use: python main.py --cli --help")
        sys.exit(0)
    
    if args.cli:
        sys.argv = ['cli.py'] + remaining
        from password_tool.cli import run_cli
        run_cli()
    else:
        from password_tool.gui import run_gui
        run_gui()


if __name__ == '__main__':
    main()
