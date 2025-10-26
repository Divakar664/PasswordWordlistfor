import itertools
import re
from datetime import datetime


class WordlistGenerator:
    def __init__(self):
        self.leetspeak_map = {
            'a': ['a', '4', '@'],
            'e': ['e', '3'],
            'i': ['i', '1', '!'],
            'o': ['o', '0'],
            's': ['s', '5', '$'],
            't': ['t', '7'],
            'l': ['l', '1'],
            'g': ['g', '9'],
            'b': ['b', '8'],
        }
        
        self.common_suffixes = [
            '!', '!!', '!!!', '@', '#', '$',
            '123', '1234', '12345',
            '2024', '2025', '2026',
        ]
        
        self.common_years = [str(year) for year in range(1950, 2030)]
    
    def generate_leetspeak_variations(self, word, max_substitutions=2):
        """Generate leetspeak variations of a word."""
        variations = set()
        word_lower = word.lower()
        
        variations.add(word)
        variations.add(word_lower)
        variations.add(word.upper())
        variations.add(word.capitalize())
        
        leet_positions = []
        for i, char in enumerate(word_lower):
            if char in self.leetspeak_map:
                leet_positions.append((i, char))
        
        for num_subs in range(1, min(max_substitutions + 1, len(leet_positions) + 1)):
            for positions in itertools.combinations(leet_positions, num_subs):
                for replacements in itertools.product(*[self.leetspeak_map[char] for _, char in positions]):
                    word_list = list(word_lower)
                    for (pos, _), replacement in zip(positions, replacements):
                        word_list[pos] = replacement
                    variations.add(''.join(word_list))
                    variations.add(''.join(word_list).capitalize())
        
        return list(variations)
    
    def add_common_patterns(self, base_words):
        """Add common password patterns to base words."""
        wordlist = set(base_words)
        
        for word in base_words:
            wordlist.add(word)
            wordlist.add(word.lower())
            wordlist.add(word.upper())
            wordlist.add(word.capitalize())
            
            for suffix in self.common_suffixes:
                wordlist.add(f"{word}{suffix}")
                wordlist.add(f"{word.capitalize()}{suffix}")
            
            for year in self.common_years:
                wordlist.add(f"{word}{year}")
                wordlist.add(f"{word.capitalize()}{year}")
                wordlist.add(f"{year}{word}")
            
            if len(word) > 2:
                wordlist.add(word[::-1])
                wordlist.add(f"{word}{word}")
        
        return list(wordlist)
    
    def generate_combinations(self, words, max_length=2, separator=''):
        """Generate combinations of words."""
        combinations = set()
        
        for length in range(1, max_length + 1):
            for combo in itertools.permutations(words, length):
                combinations.add(separator.join(combo))
                combinations.add(separator.join([w.capitalize() for w in combo]))
        
        return list(combinations)
    
    def generate_date_variations(self, dates):
        """Generate variations of dates in different formats."""
        variations = set()
        
        for date in dates:
            cleaned = re.sub(r'[^0-9]', '', date)
            
            if len(cleaned) == 8:
                year = cleaned[:4]
                month = cleaned[4:6]
                day = cleaned[6:8]
                
                variations.add(f"{year}{month}{day}")
                variations.add(f"{day}{month}{year}")
                variations.add(f"{month}{day}{year}")
                variations.add(f"{day}/{month}/{year}")
                variations.add(f"{month}/{day}/{year}")
                variations.add(f"{day}-{month}-{year}")
                variations.add(f"{month}-{day}-{year}")
                variations.add(f"{year[-2:]}{month}{day}")
                variations.add(f"{day}{month}{year[-2:]}")
            elif len(cleaned) == 6:
                variations.add(cleaned)
                variations.add(f"{cleaned[:2]}/{cleaned[2:4]}/{cleaned[4:]}")
                variations.add(f"{cleaned[:2]}-{cleaned[2:4]}-{cleaned[4:]}")
            else:
                variations.add(cleaned)
        
        return list(variations)
    
    def generate_custom_wordlist(self, user_inputs):
        """
        Generate a custom wordlist based on user inputs.
        
        Args:
            user_inputs: Dictionary with keys like 'names', 'dates', 'pets', 'keywords'
        
        Returns:
            List of generated passwords/words
        """
        wordlist = set()
        base_words = []
        
        for key in ['names', 'pets', 'keywords', 'places', 'favorites']:
            if key in user_inputs and user_inputs[key]:
                if isinstance(user_inputs[key], list):
                    base_words.extend(user_inputs[key])
                else:
                    base_words.extend([w.strip() for w in user_inputs[key].split(',') if w.strip()])
        
        base_words = [w for w in base_words if w]
        
        for word in base_words:
            wordlist.add(word)
        
        if 'dates' in user_inputs and user_inputs['dates']:
            if isinstance(user_inputs['dates'], list):
                dates = user_inputs['dates']
            else:
                dates = [d.strip() for d in user_inputs['dates'].split(',') if d.strip()]
            
            date_variations = self.generate_date_variations(dates)
            wordlist.update(date_variations)
            base_words.extend(date_variations)
        
        wordlist.update(self.add_common_patterns(base_words))
        
        for word in list(base_words):
            if len(word) >= 3:
                leet_variations = self.generate_leetspeak_variations(word, max_substitutions=2)
                wordlist.update(leet_variations)
        
        if len(base_words) >= 2:
            combinations = self.generate_combinations(base_words[:5], max_length=2)
            wordlist.update(combinations)
            
            combinations_with_separator = self.generate_combinations(base_words[:3], max_length=2, separator='_')
            wordlist.update(combinations_with_separator)
        
        wordlist = [w for w in wordlist if w and len(w) >= 3]
        
        return sorted(wordlist)
    
    def save_wordlist(self, wordlist, filename):
        """Save wordlist to a file."""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                for word in wordlist:
                    f.write(f"{word}\n")
            return True, f"Wordlist saved to {filename} ({len(wordlist)} entries)"
        except Exception as e:
            return False, f"Error saving wordlist: {str(e)}"
    
    def get_statistics(self, wordlist):
        """Get statistics about the generated wordlist."""
        if not wordlist:
            return {
                'total_entries': 0,
                'avg_length': 0,
                'min_length': 0,
                'max_length': 0
            }
        
        lengths = [len(w) for w in wordlist]
        
        return {
            'total_entries': len(wordlist),
            'avg_length': round(sum(lengths) / len(lengths), 2),
            'min_length': min(lengths),
            'max_length': max(lengths),
            'unique_entries': len(set(wordlist))
        }
