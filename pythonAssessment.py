"""
Text Analysis Tool for News Articles
Performs various text analysis tasks on given news articles.
"""

import re
from collections import Counter
from pathlib import Path


class TextAnalyzer:
    """A comprehensive text analyzer for news articles."""
    
    def __init__(self, text):
        """Initialize the analyzer with text content."""
        self.text = text
        self.sentences = self._extract_sentences()
        self.words = self._extract_words()
        self.paragraphs = self._extract_paragraphs()
    
    def _extract_sentences(self):
        """Extract sentences from the text."""
        # Split by common sentence delimiters
        sentence_pattern = r'[.!?]+'
        sentences = re.split(sentence_pattern, self.text)
        return [s.strip() for s in sentences if s.strip()]
    
    def _extract_words(self):
        """Extract words from the text (lowercase, alphanumeric only)."""
        words = re.findall(r'\b[a-z]+\b', self.text.lower())
        return words
    
    def _extract_paragraphs(self):
        """Extract paragraphs from the text."""
        paragraphs = self.text.split('\n\n')
        return [p.strip() for p in paragraphs if p.strip()]
    
    def get_word_count(self):
        """Return the total number of words."""
        return len(self.words)
    
    def get_sentence_count(self):
        """Return the total number of sentences."""
        return len(self.sentences)
    
    def get_paragraph_count(self):
        """Return the total number of paragraphs."""
        return len(self.paragraphs)
    
    def get_character_count(self, include_spaces=True):
        """Return the character count."""
        if include_spaces:
            return len(self.text)
        return len(self.text.replace(' ', ''))
    
    def get_average_word_length(self):
        """Return the average length of words."""
        if not self.words:
            return 0
        return round(sum(len(word) for word in self.words) / len(self.words), 2)
    
    def get_average_sentence_length(self):
        """Return the average number of words per sentence."""
        if not self.sentences:
            return 0
        sentence_words = [len(re.findall(r'\b[a-z]+\b', s.lower())) for s in self.sentences]
        return round(sum(sentence_words) / len(sentence_words), 2)
    
    def get_unique_words(self):
        """Return the count of unique words."""
        return len(set(self.words))
    
    def get_most_common_words(self, n=10):
        """Return the n most common words with their frequencies."""
        # Filter out common stop words
        stop_words = {
            'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
            'of', 'with', 'by', 'is', 'are', 'was', 'were', 'be', 'been', 'being',
            'have', 'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could',
            'should', 'may', 'might', 'must', 'can', 'it', 'that', 'this', 'as',
            'if', 'from', 'which', 'who', 'what', 'when', 'where', 'why', 'how'
        }
        filtered_words = [word for word in self.words if word not in stop_words]
        word_counts = Counter(filtered_words)
        return word_counts.most_common(n)
    
    def get_lexical_diversity(self):
        """Return the lexical diversity ratio (unique words / total words)."""
        if self.get_word_count() == 0:
            return 0
        return round(self.get_unique_words() / self.get_word_count(), 2)
    
    def get_flesch_kincaid_grade(self):
        """
        Calculate the Flesch-Kincaid Grade Level.
        A score of 8.9 means content is easily understood by an 8th grader.
        """
        if self.get_word_count() == 0 or self.get_sentence_count() == 0:
            return 0
        
        # Count syllables in all words
        syllable_count = sum(self._count_syllables(word) for word in self.words)
        
        grade = (
            0.39 * (self.get_word_count() / self.get_sentence_count()) +
            11.8 * (syllable_count / self.get_word_count()) -
            15.59
        )
        return round(max(0, grade), 2)
    
    @staticmethod
    def _count_syllables(word):
        """Estimate syllable count for a word."""
        word = word.lower()
        syllable_count = 0
        vowels = 'aeiouy'
        previous_was_vowel = False
        
        for char in word:
            is_vowel = char in vowels
            if is_vowel and not previous_was_vowel:
                syllable_count += 1
            previous_was_vowel = is_vowel
        
        # Adjustments
        if word.endswith('e'):
            syllable_count -= 1
        if word.endswith('le') and len(word) > 2 and word[-3] not in vowels:
            syllable_count += 1
        
        return max(1, syllable_count)
    
    def count_specific_word(self, word):
        """
        Count the occurrences of a specific word in the text.
        
        Args:
            word (str): The word to search for
            
        Returns:
            int: The number of occurrences of the word
        """
        word_lower = word.lower()
        count = self.words.count(word_lower)
        return count
    
    def identify_most_common_word(self):
        """
        Identify the most common word in the text (excluding stop words).
        
        Returns:
            str: The most common word, or empty string if no words found
        """
        most_common = self.get_most_common_words(1)
        if most_common:
            return most_common[0][0]
        return ""
    
    def get_all_statistics(self):
        """Return a comprehensive dictionary of all text statistics."""
        return {
            'word_count': self.get_word_count(),
            'sentence_count': self.get_sentence_count(),
            'paragraph_count': self.get_paragraph_count(),
            'character_count': self.get_character_count(),
            'character_count_no_spaces': self.get_character_count(include_spaces=False),
            'unique_words': self.get_unique_words(),
            'average_word_length': self.get_average_word_length(),
            'average_sentence_length': self.get_average_sentence_length(),
            'lexical_diversity': self.get_lexical_diversity(),
            'flesch_kincaid_grade': self.get_flesch_kincaid_grade(),
            'most_common_words': self.get_most_common_words(10),
        }
    
    def print_report(self):
        """Print a formatted text analysis report."""
        stats = self.get_all_statistics()
        
        print("\n" + "=" * 60)
        print("TEXT ANALYSIS REPORT")
        print("=" * 60)
        print(f"\nBasic Statistics:")
        print(f"  Word Count:                {stats['word_count']}")
        print(f"  Sentence Count:            {stats['sentence_count']}")
        print(f"  Paragraph Count:           {stats['paragraph_count']}")
        print(f"  Character Count:           {stats['character_count']}")
        print(f"  Character Count (no spaces): {stats['character_count_no_spaces']}")
        
        print(f"\nWord Analysis:")
        print(f"  Unique Words:              {stats['unique_words']}")
        print(f"  Average Word Length:       {stats['average_word_length']} characters")
        print(f"  Lexical Diversity:         {stats['lexical_diversity']} (unique/total)")
        
        print(f"\nSentence Analysis:")
        print(f"  Average Sentence Length:   {stats['average_sentence_length']} words")
        
        print(f"\nReadability:")
        print(f"  Flesch-Kincaid Grade:      {stats['flesch_kincaid_grade']}")
        
        print(f"\nTop 10 Most Common Words (excluding stop words):")
        for i, (word, count) in enumerate(stats['most_common_words'], 1):
            print(f"  {i:2d}. {word:<20} {count:3d} times")
        
        print("\n" + "=" * 60 + "\n")


def analyze_file(file_path):
    """Analyze a text file and print the report."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            text = file.read()
        
        analyzer = TextAnalyzer(text)
        analyzer.print_report()
        return analyzer
    
    except FileNotFoundError:
        print(f"Error: File '{file_path}' not found.")
        return None
    except Exception as e:
        print(f"Error reading file: {e}")
        return None


def analyze_text(text):
    """Analyze text string and print the report."""
    analyzer = TextAnalyzer(text)
    analyzer.print_report()
    return analyzer


def count_specific_word(text, word):
    """
    Count the occurrences of a specific word in the given text.
    
    Args:
        text (str): The text to search through
        word (str): The word to count
        
    Returns:
        int: The number of occurrences of the word in the text
    """
    # Convert to lowercase for case-insensitive matching
    text_lower = text.lower()
    word_lower = word.lower()
    
    # Extract words using regex to match word boundaries
    words = re.findall(r'\b[a-z]+\b', text_lower)
    
    # Count occurrences
    count = words.count(word_lower)
    return count


def identify_most_common_word(text):
    """
    Identify the most common word in the given text (excluding stop words).
    
    Args:
        text (str): The text to analyze
        
    Returns:
        str: The most common word, or empty string if no words found
    """
    analyzer = TextAnalyzer(text)
    return analyzer.identify_most_common_word()


def calculate_average_word_length(text):
    """
    Calculate the average length of words in the given text.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        float: The average word length (excluding punctuation and special characters)
    """
    analyzer = TextAnalyzer(text)
    return analyzer.get_average_word_length()


def count_paragraphs(text):
    """
    Count the number of paragraphs in the given text.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        int: The number of paragraphs (defined by empty lines between blocks of text)
    """
    analyzer = TextAnalyzer(text)
    return analyzer.get_paragraph_count()


def count_sentences(text):
    """
    Count the number of sentences in the given text.
    
    Args:
        text (str): The text to analyze
        
    Returns:
        int: The number of sentences (defined by periods, exclamation marks, and question marks)
    """
    analyzer = TextAnalyzer(text)
    return analyzer.get_sentence_count()


if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        # Analyze file provided as command line argument
        file_path = sys.argv[1]
        analyze_file(file_path)
    else:
        # Example usage with sample text
        sample_article = """
        ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation
        
ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the “Apple Pie Master,” this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. “This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results,” Doe explained.

Unpacking the Technology

The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, “The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one.”

Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.

User-Friendly Features

ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. “We want to cater to all taste preferences, from the traditional to the adventurous,” said marketing director, Tom Nguyen.

The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.

Environmental and Economic Impact

ACME Inc. is also proud of the Apple Pie Master’s environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. “Sustainability is at the core of all our product designs,” emphasized environmental consultant Lisa Green, who collaborated on the project.

Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.

Market Response and Availability

The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, “It’s like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings.”

ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.

The Future of Automated Baking

Looking ahead, ACME Inc. plans to expand its range of automated baking machines. “The Apple Pie Master is just the beginning,” said CEO Jane Doe. “We’re exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking.”

The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations.


        """
        
        print("Analyzing sample article...\n")
        analyze_text(sample_article)
        
        # Demonstrate count_specific_word function
        print("\n" + "=" * 60)
        print("WORD COUNT DEMONSTRATION")
        print("=" * 60)
        
        search_words = ["artificial", "learning", "development", "technology"]
        for search_word in search_words:
            count = count_specific_word(sample_article, search_word)
            print(f"Count of '{search_word}': {count}")
        
        # Demonstrate identify_most_common_word function
        print("\n" + "=" * 60)
        print("MOST COMMON WORD IDENTIFICATION")
        print("=" * 60)
        
        most_common = identify_most_common_word(sample_article)
        print(f"Most common word: '{most_common}'")
        
        # Demonstrate calculate_average_word_length function
        print("\n" + "=" * 60)
        print("AVERAGE WORD LENGTH CALCULATION")
        print("=" * 60)
        
        avg_length = calculate_average_word_length(sample_article)
        print(f"Average word length: {avg_length} characters")
        
        # Demonstrate count_paragraphs function
        print("\n" + "=" * 60)
        print("PARAGRAPH COUNT")
        print("=" * 60)
        
        paragraph_count = count_paragraphs(sample_article)
        print(f"Number of paragraphs: {paragraph_count}")
        
        # Demonstrate count_sentences function
        print("\n" + "=" * 60)
        print("SENTENCE COUNT")
        print("=" * 60)
        
        sentence_count = count_sentences(sample_article)
        print(f"Number of sentences: {sentence_count}")
        
        print("=" * 60 + "\n")
