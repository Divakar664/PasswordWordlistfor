import argparse
import sys
from .password_analyzer import PasswordAnalyzer
from .wordlist_generator import WordlistGenerator


def run_cli():
    """Run the CLI interface."""
    parser = argparse.ArgumentParser(
        description='Password Strength Analyzer and Custom Wordlist Generator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  Analyze a password:
    python cli.py analyze --password "MyP@ssw0rd123"
    
  Analyze with user inputs:
    python cli.py analyze --password "MyP@ssw0rd123" --user-inputs "john,smith,fluffy"
    
  Generate a wordlist:
    python cli.py generate --names "john,jane" --dates "19900515" --pets "fluffy,buddy" --output wordlist.txt
    
  Generate and display statistics:
    python cli.py generate --keywords "password,admin,user" --output custom.txt --stats
        '''
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    analyze_parser = subparsers.add_parser('analyze', help='Analyze password strength')
    analyze_parser.add_argument('--password', '-p', required=True, help='Password to analyze')
    analyze_parser.add_argument('--user-inputs', '-u', help='Comma-separated list of user-specific words')
    analyze_parser.add_argument('--json', action='store_true', help='Output in JSON format')
    
    generate_parser = subparsers.add_parser('generate', help='Generate custom wordlist')
    generate_parser.add_argument('--names', help='Comma-separated list of names')
    generate_parser.add_argument('--dates', help='Comma-separated list of dates (YYYYMMDD format)')
    generate_parser.add_argument('--pets', help='Comma-separated list of pet names')
    generate_parser.add_argument('--keywords', help='Comma-separated list of keywords')
    generate_parser.add_argument('--places', help='Comma-separated list of places')
    generate_parser.add_argument('--favorites', help='Comma-separated list of favorite things')
    generate_parser.add_argument('--output', '-o', required=True, help='Output filename for wordlist')
    generate_parser.add_argument('--stats', action='store_true', help='Show wordlist statistics')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    if args.command == 'analyze':
        analyzer = PasswordAnalyzer()
        
        user_inputs = []
        if args.user_inputs:
            user_inputs = [w.strip() for w in args.user_inputs.split(',') if w.strip()]
        
        analysis = analyzer.analyze_password(args.password, user_inputs=user_inputs)
        
        if args.json:
            import json
            print(json.dumps(analysis, indent=2))
        else:
            report = analyzer.format_analysis_report(analysis)
            print(report)
    
    elif args.command == 'generate':
        generator = WordlistGenerator()
        
        user_inputs = {}
        if args.names:
            user_inputs['names'] = args.names
        if args.dates:
            user_inputs['dates'] = args.dates
        if args.pets:
            user_inputs['pets'] = args.pets
        if args.keywords:
            user_inputs['keywords'] = args.keywords
        if args.places:
            user_inputs['places'] = args.places
        if args.favorites:
            user_inputs['favorites'] = args.favorites
        
        if not user_inputs:
            print("Error: Please provide at least one input (names, dates, pets, keywords, places, or favorites)")
            sys.exit(1)
        
        print("Generating custom wordlist...")
        wordlist = generator.generate_custom_wordlist(user_inputs)
        
        success, message = generator.save_wordlist(wordlist, args.output)
        print(message)
        
        if success and args.stats:
            stats = generator.get_statistics(wordlist)
            print("\nWordlist Statistics:")
            print(f"  Total entries: {stats['total_entries']}")
            print(f"  Unique entries: {stats['unique_entries']}")
            print(f"  Average length: {stats['avg_length']} characters")
            print(f"  Min length: {stats['min_length']} characters")
            print(f"  Max length: {stats['max_length']} characters")


if __name__ == '__main__':
    run_cli()
