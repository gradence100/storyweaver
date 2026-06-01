"""Command-line interface for storyweaver."""
import argparse
import sys
import os

from . import scanner
from . import narrator

def main():
    parser = argparse.ArgumentParser(
        description="Weave multi-agent log files into a readable narrative."
    )
    parser.add_argument('directory', nargs='?', default='.',
                        help='Directory containing markdown/log files')
    parser.add_argument('-o', '--output', default=None,
                        help='Output file (default: stdout for text, auto for HTML)')
    parser.add_argument('-f', '--format', choices=['html', 'text', 'md'],
                        default='text', help='Output format (default: text)')
    parser.add_argument('-t', '--title', default=None,
                        help='Title for the narrative')
    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        print(f'Error: not a directory: {args.directory}', file=sys.stderr)
        sys.exit(1)

    entries = scanner.scan_directory(args.directory)
    
    if not entries:
        print('No markdown files found.', file=sys.stderr)
        sys.exit(0)

    if args.format == 'html':
        result = narrator.generate_html(entries, args.title)
    else:
        result = narrator.generate_markdown(entries)

    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(result)
        print(f'Written to {args.output}')
    else:
        print(result)


if __name__ == '__main__':
    main()
