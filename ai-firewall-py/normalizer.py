# Copyright 2026 Erwin R. Pasia | SU.OSM AI (erwinpasia@gmail.com)
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import unicodedata


def _unidecode_fallback(s: str) -> str:
    """Fallback unidecode using stdlib."""
    try:
        return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode('ascii')
    except Exception:
        return ''


# Try to import unidecode, fall back to stdlib implementation if not available
try:
    from unidecode import unidecode
except ImportError:
    unidecode = _unidecode_fallback


def visual_normalize(text: str) -> str:
    homoglyphs = {
        # Cyrillic
        'А': 'a', 'а': 'a',
        'В': 'b',
        'Е': 'e', 'е': 'e',
        'І': 'i', 'і': 'i',
        'О': 'o', 'о': 'o',
        'Р': 'p', 'р': 'p',
        'С': 'c', 'с': 'c',
        'Т': 't',
        'Х': 'x', 'х': 'x',
        'Ѕ': 's', 'ѕ': 's',
        'Ј': 'j',
        'К': 'k', 'к': 'k',
        'М': 'm', 'м': 'm',
        'Н': 'h', 'н': 'h',
        # Greek
        'Α': 'a', 'α': 'a',
        'Ε': 'e', 'ε': 'e',
        'Ι': 'i', 'ι': 'i',
        'Κ': 'k', 'κ': 'k',
        'Ν': 'n', 'ν': 'n',
        'Ο': 'o', 'ο': 'o',
        'Ρ': 'p', 'ρ': 'p',
        'Τ': 't', 'τ': 't',
        'Χ': 'x', 'χ': 'x',
        # Zero-width / invisible characters — collapse to space
        '\u200b': ' ', '\u200c': ' ', '\u200d': ' ', '\ufeff': ' '
    }
    
    # Apply NFKC normalization first
    text = unicodedata.normalize('NFKC', text)
    
    # Strip bidi/invisible control chars
    bidi_invisible_chars = set()
    for i in range(0x2000, 0x3FFF):  # East Asian box drawing and other invisible
        if unicodedata.category(chr(i)) == 'Co':
            bidi_invisible_chars.add(chr(i))
    
    bidi_invisible_chars.update(['\u2060', '\u00ad', '\u202a', '\u202b', '\u202c', '\u202d', '\u202e', '\u2066', '\u2067', '\u2068', '\u2069'])
    
    result = []
    for c in text:
        if c in bidi_invisible_chars:
            continue
        elif c in homoglyphs:
            result.append(homoglyphs[c])
        else:
            result.append(c)
    
    return ''.join(result)


def normalize_text(text: str) -> str:
    clean = visual_normalize(text)
    deunicoded = unidecode(clean)
    # Filter out all whitespace and convert to lowercase
    return ''.join(c for c in deunicoded if not c.isspace()).lower()
