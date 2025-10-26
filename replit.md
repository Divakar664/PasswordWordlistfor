# Password Strength Analyzer & Custom Wordlist Generator

## Overview
A comprehensive Python tool for analyzing password strength and generating custom wordlists for security testing. The application provides dual interfaces (CLI and GUI) and uses industry-standard libraries for password strength assessment.

**Created:** October 24, 2025  
**Language:** Python 3.11  
**Key Libraries:** zxcvbn-python, nltk, tkinter

## Purpose and Goals
- Analyze password strength using multiple methods (zxcvbn, Shannon entropy, charset entropy)
- Generate custom wordlists based on user-specific information (names, dates, pets, keywords)
- Apply common password patterns (leetspeak, year appending, case variations)
- Export wordlists in .txt format compatible with password cracking tools
- Provide both CLI and GUI interfaces for maximum flexibility

## Project Structure
```
.
├── main.py                  # Main entry point (GUI/CLI selector)
├── password_analyzer.py     # Password strength analysis module
├── wordlist_generator.py    # Custom wordlist generation module
├── cli.py                   # Command-line interface
├── gui.py                   # Tkinter GUI interface
├── pyproject.toml          # Python project configuration
└── replit.md               # Project documentation
```

## Features

### Password Analyzer
- **zxcvbn Analysis:** Industry-standard password strength estimation
- **Entropy Calculations:** Both Shannon entropy and charset-based entropy
- **Pattern Detection:** Identifies common weak patterns (sequential numbers, repeated characters, keyboard patterns)
- **Crack Time Estimates:** Multiple estimation methods for password breaking time
- **User Input Awareness:** Can check passwords against user-specific information

### Wordlist Generator
- **User Input Processing:** Accepts names, dates, pets, keywords, places, and favorites
- **Leetspeak Variations:** Generates common character substitutions (a→4, e→3, i→1, etc.)
- **Common Patterns:** Adds years, numbers, special characters, and suffixes
- **Date Formatting:** Multiple date format variations (YYYYMMDD, DD/MM/YYYY, etc.)
- **Word Combinations:** Creates permutations of input words
- **Case Variations:** Uppercase, lowercase, and capitalized versions
- **Statistics:** Provides detailed statistics about generated wordlists

## Usage

### GUI Mode (Default)
```bash
python main.py
```
or
```bash
python main.py --gui
```

The GUI provides two tabs:
1. **Password Analyzer:** Analyze password strength with detailed feedback
2. **Wordlist Generator:** Create custom wordlists with preview and statistics

### CLI Mode

**Analyze Password:**
```bash
python main.py --cli analyze --password "MyP@ssw0rd123"
python main.py --cli analyze --password "MyP@ssw0rd" --user-inputs "john,smith,fluffy"
python main.py --cli analyze --password "test123" --json
```

**Generate Wordlist:**
```bash
python main.py --cli generate --names "john,jane" --dates "19900515" --pets "fluffy" --output wordlist.txt
python main.py --cli generate --keywords "password,admin" --output custom.txt --stats
python main.py --cli generate --names "alice" --dates "20000101" --pets "buddy" --places "boston" --output targeted.txt --stats
```

## Recent Changes
- **October 24, 2025:** Initial project creation
  - Implemented password analyzer with zxcvbn and entropy calculations
  - Created wordlist generator with pattern transformations
  - Built CLI interface with argparse
  - Developed GUI interface with tkinter
  - Added comprehensive pattern detection and analysis features

## Dependencies
- **zxcvbn-python:** Password strength estimation library
- **nltk:** Natural Language Toolkit (for text processing)
- **tkinter:** GUI framework (built-in with Python)
- **argparse:** CLI argument parsing (built-in with Python)

## Architecture Decisions

### Modular Design
The application is split into focused modules:
- `password_analyzer.py`: Handles all password analysis logic
- `wordlist_generator.py`: Manages wordlist generation and transformations
- `cli.py`: Command-line interface implementation
- `gui.py`: Graphical user interface implementation
- `main.py`: Entry point and interface selector

### Pattern Generation Strategy
The wordlist generator uses multiple transformation techniques:
1. **Base variations:** Case transformations (upper, lower, capitalize)
2. **Leetspeak:** Character substitutions with configurable depth
3. **Suffixes:** Common numbers and special characters
4. **Years:** Range from 1950-2029 for historical and future dates
5. **Combinations:** Word permutations with various separators
6. **Date formats:** Multiple international date format variations

### Security Considerations
- Passwords are masked in GUI by default with toggle option
- No passwords are logged or stored
- Generated wordlists are exported to user-specified files only
- Tool is designed for ethical security testing and education

## User Preferences
None specified yet.

## Future Enhancements (Next Phase)
- Dictionary attack simulation against sample passwords
- Advanced pattern rules (more substitution types)
- Wordlist templates for different attack scenarios
- Password generation suggestions based on strength analysis
- Batch processing for multiple password analysis from file input
