import re
import random

def generate_quiz_from_text(text):
    # Split text into sentences
    sentences = re.split(r'(?<=[.!?]) +|\n+', text)
    
    # Filter sentences to get reasonable ones for questions
    valid_sentences = [s.strip() for s in sentences if 40 < len(s.strip()) < 200]
    
    # Provide fallback sentences if text extraction was poor or document too short
    if len(valid_sentences) < 5:
        fallback = [
            "The document provided requires additional content to generate a full quiz.",
            "Text extraction works best on standard paragraphs rather than lists.",
            "A document with rich descriptive text yields the best quiz questions.",
            "Uploading scanned images requires OCR which is not included by default.",
            "This placeholder is generated because the system found limited text."
        ]
        valid_sentences.extend(fallback)
        
    # Pick up to 5 random sentences
    random.shuffle(valid_sentences)
    selected = valid_sentences[:5]
    
    quiz_data = []
    
    # Generic distractors (wrong options)
    distractors = [
        "Analysis", "System", "Process", "Data", "Information", 
        "Structure", "Application", "Method", "Theory", "Result", 
        "Concept", "Network", "Function", "Model", "Environment",
        "Algorithm", "Variable", "Component", "Software", "Hardware"
    ]
    
    for sentence in selected:
        # Find potential words to blank out (alphabetic words over 5 letters)
        words = [w for w in sentence.split() if w.isalpha() and len(w) > 5]
        
        if words:
            target_word = random.choice(words)
        else:
            # Fallback if no long words exist in the sentence
            all_words = sentence.split()
            target_word = all_words[-1].strip('.!?') if all_words else "None"
            
        if not target_word:
            target_word = "Unknown"
            
        # Create a fill-in-the-blank question by replacing the target word
        # We use strict matching to avoid replacing substrings
        pattern = r'\b' + re.escape(target_word) + r'\b'
        question_text = re.sub(pattern, "_______", sentence, count=1)
        
        # Build the 4 options
        options = {target_word}
        while len(options) < 4:
            options.add(random.choice(distractors))
            
        options_list = list(options)
        random.shuffle(options_list)
        
        quiz_data.append({
            "question": f"Fill in the blank: {question_text}",
            "options": options_list,
            "answer": target_word
        })
        
    return quiz_data
