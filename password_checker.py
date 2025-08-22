import re
import math

# Small common password list
COMMON = {
    "password","123456","123456789","12345678","qwerty","abc123","football","monkey",
    "letmein","login","welcome","admin","iloveyou","dragon","sunshine","princess",
    "qwertyuiop","passw0rd","111111","123123","654321","1q2w3e4r","zaq1zaq1","baseball",
    "starwars","hello","freedom","whatever","pass123","hello","username","password123","12345","demo","test","commom","00000","22222","7777777"
}

KEYBOARD_ROWS = ["qwertyuiop","asdfghjkl","zxcvbnm","1234567890"]

def has_lower(s): return bool(re.search(r'[a-z]', s))
def has_upper(s): return bool(re.search(r'[A-Z]', s))
def has_digit(s): return bool(re.search(r'[0-9]', s))
def has_symbol(s): return bool(re.search(r'[^A-Za-z0-9]', s))

def unique_count(s): return len(set(s))

def count_sequences(s):
    """Detect ascending/descending/keyboard runs length ≥3"""
    s = s.lower()
    seq_count = 0
    
    # Alpha & digit runs
    def runs(check):
        run, found = 1, 0
        for i in range(1, len(s)):
            if check(s[i-1], s[i]): run += 1
            else:
                if run >= 3: found += 1
                run = 1
        if run >= 3: found += 1
        return found

    is_seq = lambda a,b: ord(b) == ord(a)+1
    is_seq_desc = lambda a,b: ord(b) == ord(a)-1

    seq_count += runs(lambda a,b: a.isalpha() and b.isalpha() and is_seq(a,b))
    seq_count += runs(lambda a,b: a.isalpha() and b.isalpha() and is_seq_desc(a,b))
    seq_count += runs(lambda a,b: a.isdigit() and b.isdigit() and is_seq(a,b))
    seq_count += runs(lambda a,b: a.isdigit() and b.isdigit() and is_seq_desc(a,b))

    # Keyboard row runs
    for row in KEYBOARD_ROWS:
        for i in range(len(row)-2):
            if row[i:i+3] in s: seq_count += 1

    return seq_count

def leet_normalize(s):
    return (s.lower()
              .replace('@','a').replace('$','s').replace('0','o')
              .replace('1','l').replace('!','l').replace('3','e')
              .replace('7','t').replace('9','g'))

def contains_common_word(s):
    norm = leet_normalize(s)
    if norm in COMMON: return (True, norm, True)  # exact
    for w in COMMON:
        if w in norm: return (True, w, False)     # partial
    return (False, None, None)

def looks_like_date(s):
    if re.search(r'(19|20)\d{2}[-/]?(0[1-9]|1[0-2])[-/]?(0[1-9]|[12]\d|3[01])', s): return True
    if re.search(r'(0[1-9]|[12]\d|3[01])[-/]?(0[1-9]|1[0-2])[-/]?(19|20)\d{2}', s): return True
    if re.search(r'(19|20)\d{2}', s): return True
    if re.search(r'(0[1-9]|1[0-2])[-/]?(0[1-9]|[12]\d|3[01])', s): return True
    return False

def entropy_bits(s):
    charset = 0
    if has_lower(s): charset += 26
    if has_upper(s): charset += 26
    if has_digit(s): charset += 10
    if has_symbol(s): charset += 33
    if charset == 0: charset = 1
    bits = len(s) * math.log2(charset)
    return round(bits), charset

def analyze(password):
    length = len(password)
    classes = sum([has_lower(password), has_upper(password), has_digit(password), has_symbol(password)])

    # Base score
    score = min(40, length * 2)

    # Variety
    score += classes * 8
    if classes >= 3: score += 5
    if classes == 4: score += 5

    # Repetition
    uniq = unique_count(password)
    rep_ratio = 1 - uniq/length if length else 0
    rep_penalty = int(rep_ratio * 22)
    score -= rep_penalty

    # Sequences
    seqs = count_sequences(password)
    score -= min(30, seqs*10)

    # Dictionary
    dict_hit, word, exact = contains_common_word(password)
    if dict_hit: score -= 35 if exact else 18

    # Dates
    if looks_like_date(password): score -= 12

    score = max(0, min(100, score))

    # Entropy
    bits, charset = entropy_bits(password)

    # Label
    if score < 25: label = "Very Weak"
    elif score < 50: label = "Weak"
    elif score < 70: label = "Fair"
    elif score < 85: label = "Good"
    else: label = "Strong"

    return {
        "score": score,
        "label": label,
        "length": length,
        "entropy_bits": bits,
        "charset_size": charset,
        "dict_hit": word,
        "sequences": seqs,
        "repeat_ratio": round(rep_ratio,2)
    }

# --- Run demo ---
if __name__ == "__main__":
    while True:
        pw = input("\nEnter a password (or 'exit' to quit): ")
        if pw.lower() == "exit":
            break
        result = analyze(pw)
        print(f"\nScore: {result['score']}/100 ({result['label']})")
        print(f"Length: {result['length']}, Entropy: {result['entropy_bits']} bits, Charset: {result['charset_size']}")
        if result['dict_hit']: print(f"⚠️ Contains common word: {result['dict_hit']}")
        if result['sequences']: print(f"⚠️ Found sequences: {result['sequences']}")
        if result['repeat_ratio'] > 0.25: print(f"⚠️ High repetition ratio: {result['repeat_ratio']}")
