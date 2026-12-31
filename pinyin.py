"""Correct CV and CG tone colors without changing the generated pronunciation."""

import re
import unicodedata


_TONE_SPAN = re.compile(
    r"""(<span\s+class\s*=\s*["']tone)[1-5](["']\s*>)([^<]+)(</span>)"""
)
_MARKS = {"\u0304": "1", "\u0301": "2", "\u030c": "3", "\u0300": "4"}


def _correct_span(match):
    prefix, closing, syllable, end = match.groups()
    # NFD separates the tone mark from the vowel, including the diaeresis in ü.
    marks = [_MARKS[c] for c in unicodedata.normalize("NFD", syllable) if c in _MARKS]
    if len(marks) > 1:
        return match.group(0)
    tone = marks[0] if marks else "5"
    return prefix + tone + closing + syllable + end


def format_field_value(button_name, key, value):
    text = str(value)
    if button_name in {"CV", "CG"} and key in {"pinyin", "example_pinyin", "notes"}:
        return _TONE_SPAN.sub(_correct_span, text)
    return text
