import re
from collections import Counter

def extract_questions_from_text(text):
    """
    A basic heuristic function to extract potential questions from raw PDF text.
    Looks for question marks or patterns like "Q.1", "Q1.", etc.
    """
    if not text:
        return []
    
    # Split text by common delimiters or newlines
    lines = [line.strip() for line in text.replace('\\n', '\n').split('\n') if line.strip()]
    questions = []
    
    for line in lines:
        # Match common question patterns: Q.1, 1., Q1
        if re.match(r'^(Q\.?\s*\d+|[1-9][0-9]*\.)', line, re.IGNORECASE) or line.endswith('?'):
            # Filter out very short strings which might be false positives
            if len(line) > 15:
                questions.append(line)
                
    return questions

def analyze_repeated_questions(pyq_texts):
    """
    pyq_texts: List of strings (text of different question papers)
    Returns: A list of dicts with question excerpts and frequency.
    """
    all_questions = []
    for text in pyq_texts:
        all_questions.extend(extract_questions_from_text(text))
        
    # Basic normalization for matching (lowercase, remove punctuation at end)
    normalized = []
    raw_mapping = {}
    
    import string
    
    for q in all_questions:
        norm = q.lower().strip(string.punctuation).strip()
        # removing "q1", "q.1" prefixes for better matching
        norm = re.sub(r'^(q\.?\s*\d+|[1-9][0-9]*\.)\s*', '', norm)
        
        normalized.append(norm)
        if norm not in raw_mapping:
            raw_mapping[norm] = q

    counter = Counter(normalized)
    
    repeated = []
    for norm_q, count in counter.most_common(10):
        if count > 1 and len(norm_q) > 20: # Ignore very short matches
            repeated.append({
                "question": raw_mapping[norm_q],
                "frequency": count,
                "probability": min(99, count * 15 + 30) # Pseudo-probability logic
            })
            
    return repeated
