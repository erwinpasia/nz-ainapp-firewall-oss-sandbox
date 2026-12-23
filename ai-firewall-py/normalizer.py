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

from __future__ import annotations

try:
    from unidecode import unidecode
except ImportError:
    def unidecode(text: str) -> str:
        """Fallback using only stdlib to normalize Unicode text."""
        return "".join(c for c in unicodedata.normalize("NFKD", text) if c.encode("ascii").isascii())

import unicodedata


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
        # Zero-width / invisible characters — strip entirely
        '\u2060': '', '\u2061': '', '\u2062': '', '\u2063': '', '\u2064': '', '\u2065': '', '\u2066': '', '\u2067': '', '\u2068': '', '\u2069': '',
        '\u00ad': '', '\u202a': '', '\u202b': '', '\u202c': '', '\u202d': '', '\u202e': '', '\u202f': '', '\u2060': '',
        '\ufeff': '', '\u200b': '', '\u200c': '', '\u200d': '',
    }
    # Apply NFKC normalization first, then strip bidi/invisible characters
    text = unicodedata.normalize("NFKC", text)
    return "".join(homoglyphs.get(c, c) for c in text)


def normalize_text(text: str) -> str:
    clean = visual_normalize(text)
    try:
        deunicoded = unidecode(clean)
    except Exception:
        # Fallback if unidecode fails
        import re
        deunicoded = ""

    # Filter out all whitespace and convert to lowercase
    return "".join(c for c in deunicoded if not c.isspace()).lower()
