import re
from collections import Counter
import sys

def analyze_text(text):
    # Count sentences: split by . ! ? that are followed by space or end of string
    sentences = re.split(r'[.!?]+(?:\s+|$)', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    sentence_count = len(sentences)

    # Use findall to get words, this is more robust for Unicode
    words = re.findall(r'\w+', text.lower())
    
    word_count = len(words)
    unique_words = set(words)
    unique_word_count = len(unique_words)

    # 5 nejčastějších slov
    word_freq = Counter(words)
    top_5_words = word_freq.most_common(5)

    # Průměrná délka slova
    avg_word_len = sum(len(word) for word in words) / word_count if word_count > 0 else 0

    return {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "unique_word_count": unique_word_count,
        "avg_word_len": avg_word_len,
        "top_5_words": top_5_words
    }


def print_results(results):
    width = 40
    print("\n" + "+" + "-"*(width-2) + "+")
    print(f"|{'VÝSLEDKY ANALÝZY TEXTU':^{width-2}}|")
    print("+" + "-"*(width-2) + "+")
    
    metrics = [
        ("Počet slov", results['word_count']),
        ("Počet vět", results['sentence_count']),
        ("Unikátní slova", results['unique_word_count']),
        ("Prům. délka slova", f"{results['avg_word_len']:.2f}")
    ]
    
    for label, value in metrics:
        print(f"| {label:<25} | {value:>10} |")
    
    print("+" + "-"*(width-2) + "+")
    print(f"|{'NEJČASTĚJŠÍ SLOVA':^{width-2}}|")
    print("+" + "-"*26 + "+" + "-"*11 + "+")
    
    for word, count in results['top_5_words']:
        print(f"| {word:<25} | {count:>10} |")
        
    print("+" + "-"*(width-2) + "+")

if __name__ == "__main__":
    # If a text is provided as an argument, use it (for testing)
    if len(sys.argv) > 1:
        user_text = " ".join(sys.argv[1:])
    else:
        try:
            user_text = input("Zadejte text pro analýzu: ")
        except EOFError:
            user_text = ""
            
    if not user_text.strip():
        print("Nebyl zadán žádný text k analýze.")
    else:
        results = analyze_text(user_text)
        print_results(results)
