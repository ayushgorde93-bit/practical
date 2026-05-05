'''Q. Write a program to implement a lexical analyser for parts of speech. Using LEX.'''


# Lexical Analyzer for Parts of Speech (POS)

import re

# Define simple word dictionaries
nouns = {"dog", "cat", "city", "car", "tree", "boy", "girl"}
verbs = {"run", "eat", "drive", "jump", "is", "are", "was"}
adjectives = {"big", "small", "fast", "beautiful", "happy"}
adverbs = {"quickly", "slowly", "happily"}
pronouns = {"he", "she", "it", "they", "we", "i", "you"}
prepositions = {"in", "on", "at", "under", "over"}
conjunctions = {"and", "or", "but", "because"}
articles = {"a", "an", "the"}

# Function to classify words
def classify_word(word):
    word = word.lower()
    
    if word in nouns:
        return "NOUN"
    elif word in verbs:
        return "VERB"
    elif word in adjectives:
        return "ADJECTIVE"
    elif word in adverbs:
        return "ADVERB"
    elif word in pronouns:
        return "PRONOUN"
    elif word in prepositions:
        return "PREPOSITION"
    elif word in conjunctions:
        return "CONJUNCTION"
    elif word in articles:
        return "ARTICLE"
    elif re.match(r'^[0-9]+$', word):
        return "NUMBER"
    else:
        return "UNKNOWN"

# Main lexical analyzer function
def lexical_analyzer(text):
    # Tokenization (split words)
    tokens = re.findall(r'\w+', text)
    
    print("\nWord\t\tPart of Speech")
    print("----------------------------------")
    
    for token in tokens:
        pos = classify_word(token)
        print(f"{token}\t\t{pos}")

# Example input
text = input("Enter a sentence: ")
lexical_analyzer(text)

'''
# commands to perform :
sudo apt update
sudo apt install -y flex bison gcc
flex pos.l
gcc lex.yy.c -o pos -lfl
./pos

Enter a sentence:
The boy is running quickly
'''