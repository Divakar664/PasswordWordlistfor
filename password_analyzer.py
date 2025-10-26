import math
import re
from zxcvbn import zxcvbn
from collections import Counter


class PasswordAnalyzer:
    def __init__(self):
        self.common_patterns = {
            'sequential_numbers': r'(012|123|234|345|456|567|678|789|890)',
            'repeated_chars': r'(.)\1{2,}',
            'keyboard_patterns': r'(qwerty|asdf|zxcv|qazwsx|!@#\$%)',
        }
    
    def calculate_entropy(self, password):
        """Calculate Shannon entropy of the password."""
        if not password:
            return 0
        
        length = len(password)
        frequency = Counter(password)
        entropy = 0
        
        for count in frequency.values():
            probability = count / length
            entropy -= probability * math.log2(probability)
        
        total_entropy = entropy * length
        return round(total_entropy, 2)
    
    def calculate_charset_entropy(self, password):
        """Calculate entropy based on character set used."""
        if not password:
            return 0
        
        charset_size = 0
        
        if re.search(r'[a-z]', password):
            charset_size += 26
        if re.search(r'[A-Z]', password):
            charset_size += 26
        if re.search(r'[0-9]', password):
            charset_size += 10
        if re.search(r'[^a-zA-Z0-9]', password):
            charset_size += 32
        
        if charset_size == 0:
            return 0
        
        entropy = len(password) * math.log2(charset_size)
        return round(entropy, 2)
    
    def detect_patterns(self, password):
        """Detect common patterns in the password."""
        detected = []
        
        for pattern_name, pattern_regex in self.common_patterns.items():
            if re.search(pattern_regex, password.lower()):
                detected.append(pattern_name)
        
        if password.lower() == password or password.upper() == password:
            detected.append('single_case')
        
        if re.match(r'^[a-zA-Z]+[0-9]+$', password):
            detected.append('word_then_numbers')
        
        return detected
    
    def estimate_crack_time(self, entropy):
        """Estimate time to crack based on entropy (assuming 1 billion guesses/sec)."""
        guesses = 2 ** entropy
        guesses_per_second = 1_000_000_000
        seconds = guesses / (2 * guesses_per_second)
        
        if seconds < 1:
            return "Less than a second"
        elif seconds < 60:
            return f"{int(seconds)} seconds"
        elif seconds < 3600:
            return f"{int(seconds / 60)} minutes"
        elif seconds < 86400:
            return f"{int(seconds / 3600)} hours"
        elif seconds < 31536000:
            return f"{int(seconds / 86400)} days"
        elif seconds < 31536000 * 100:
            return f"{int(seconds / 31536000)} years"
        elif seconds < 31536000 * 1000:
            return f"{int(seconds / (31536000 * 100))} centuries"
        else:
            return "Millions of years"
    
    def analyze_password(self, password, user_inputs=None):
        """
        Comprehensive password analysis.
        
        Args:
            password: The password to analyze
            user_inputs: List of user-specific words (names, pets, etc.) to check against
        
        Returns:
            Dictionary containing analysis results
        """
        if not password:
            return {
                'error': 'Password cannot be empty'
            }
        
        zxcvbn_result = zxcvbn(password, user_inputs=user_inputs or [])
        
        shannon_entropy = self.calculate_entropy(password)
        charset_entropy = self.calculate_charset_entropy(password)
        patterns = self.detect_patterns(password)
        
        score_labels = {
            0: 'Very Weak',
            1: 'Weak',
            2: 'Fair',
            3: 'Strong',
            4: 'Very Strong'
        }
        
        result = {
            'password': password,
            'score': zxcvbn_result['score'],
            'score_label': score_labels[zxcvbn_result['score']],
            'shannon_entropy': shannon_entropy,
            'charset_entropy': charset_entropy,
            'crack_time_display': zxcvbn_result['crack_times_display']['offline_slow_hashing_1e4_per_second'],
            'crack_time_estimate': self.estimate_crack_time(charset_entropy),
            'patterns_detected': patterns,
            'feedback': {
                'warning': zxcvbn_result['feedback']['warning'],
                'suggestions': zxcvbn_result['feedback']['suggestions']
            },
            'length': len(password),
            'guesses': zxcvbn_result['guesses'],
            'guesses_log10': round(zxcvbn_result['guesses_log10'], 2),
            'sequence': zxcvbn_result.get('sequence', [])
        }
        
        return result
    
    def format_analysis_report(self, analysis):
        """Format analysis results as a readable report."""
        if 'error' in analysis:
            return f"Error: {analysis['error']}"
        
        report = []
        report.append("=" * 60)
        report.append("PASSWORD STRENGTH ANALYSIS REPORT")
        report.append("=" * 60)
        report.append(f"Password: {'*' * len(analysis['password'])}")
        report.append(f"Length: {analysis['length']} characters")
        report.append("")
        report.append(f"Overall Strength: {analysis['score_label']} ({analysis['score']}/4)")
        report.append("")
        report.append("ENTROPY ANALYSIS:")
        report.append(f"  Shannon Entropy: {analysis['shannon_entropy']} bits")
        report.append(f"  Charset Entropy: {analysis['charset_entropy']} bits")
        report.append("")
        report.append("CRACK TIME ESTIMATES:")
        report.append(f"  zxcvbn estimate: {analysis['crack_time_display']}")
        report.append(f"  Charset-based: {analysis['crack_time_estimate']}")
        report.append(f"  Guesses needed: 10^{analysis['guesses_log10']}")
        report.append("")
        
        if analysis['patterns_detected']:
            report.append("PATTERNS DETECTED:")
            for pattern in analysis['patterns_detected']:
                report.append(f"  - {pattern.replace('_', ' ').title()}")
            report.append("")
        
        if analysis['feedback']['warning'] or analysis['feedback']['suggestions']:
            report.append("SECURITY FEEDBACK:")
            if analysis['feedback']['warning']:
                report.append(f"  Warning: {analysis['feedback']['warning']}")
            if analysis['feedback']['suggestions']:
                for suggestion in analysis['feedback']['suggestions']:
                    report.append(f"  - {suggestion}")
            report.append("")
        
        report.append("=" * 60)
        
        return '\n'.join(report)
