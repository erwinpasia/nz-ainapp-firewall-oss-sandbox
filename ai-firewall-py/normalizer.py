# Copyright 2026 Erwin R. Pasia | SU.OSM AI (erwinpasia@gmail.com)
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from unicodedata import normalize

try:
    from unidecode import unidecode
except ImportError:
    def unidecode(s: str) -> str:
        """Fallback unidecode using stdlib only."""
        return s.encode('ascii', 'ignore').decode('ascii')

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
        # Bidi/zero-width control chars — skip entirely (they are invisible)
        '\u200b': None, '\u200c': None, '\u200d': None, '\ufeff': None, '\u2060': None, '\u00ad': None,
    }

    bidi_range = set(range(ord('\u202a'), ord('\u202e') + 1))
    zero_width_range = set(range(ord('\u2066'), ord('\u2069') + 1))
    bidi_range.update(zero_width_range)

    # Normalize NFKC first (compatibility normalization)
    text = normalize('NFKC', text)

    # Loop over chars, skip invisible/bidi control chars, apply homoglyphs
    result_chars = []
    for ch in text:
        if ch in bidi_range:
            continue  # skip invisible bdi/zero-width chars
        elif ch in homoglyphs and homoglyphs[ch] is not None:
            result_chars.append(homoglyphs[ch])
        else:
            result_chars.append(ch)

    return "".join(result_chars)

def normalize_text(text: str) -> str:
    clean = visual_normalize(text)
    deunicoded = unidecode(clean)
    # Filter out all whitespace and convert to lowercase
    return "".join(c for c in deunicoded if not c.isspace()).lower()
