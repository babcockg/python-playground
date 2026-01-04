#!/usr/bin/env python3
"""
Utility functions for getting the display length of international character strings.

This module provides several approaches to measure string lengths that work correctly
with international characters, emojis, and other Unicode content.
"""

from wcwidth import wcswidth, wcwidth
from unidecode import unidecode
import unicodedata


def get_display_length(text):
    """
    Get the visual display width of a string containing international characters.
    
    This is the most commonly used function - it returns the number of terminal
    columns the string would occupy when displayed.
    
    Args:
        text (str): The string to measure
        
    Returns:
        int: The display width in terminal columns
        
    Examples:
        >>> get_display_length("Hello")
        5
        >>> get_display_length("你好")  # Chinese characters are wide
        4
        >>> get_display_length("café")
        4
    """
    width = wcswidth(text)
    return width if width is not None else len(text)


def get_byte_length(text, encoding='utf-8'):
    """
    Get the byte length of a string when encoded.
    
    Args:
        text (str): The string to measure
        encoding (str): The encoding to use (default: utf-8)
        
    Returns:
        int: The number of bytes
        
    Examples:
        >>> get_byte_length("Hello")
        5
        >>> get_byte_length("你好")  # Each Chinese char is 3 bytes in UTF-8
        6
    """
    return len(text.encode(encoding))


def get_character_count(text):
    """
    Get the number of Unicode code points in a string.
    
    Args:
        text (str): The string to measure
        
    Returns:
        int: The number of Unicode code points
        
    Examples:
        >>> get_character_count("Hello")
        5
        >>> get_character_count("你好")
        2
        >>> get_character_count("👨‍👩‍👧‍👦")  # Family emoji with ZWJ sequences
        7
    """
    return len(text)


def get_ascii_equivalent_length(text):
    """
    Get the length of the ASCII transliteration of a string.
    
    Args:
        text (str): The string to transliterate and measure
        
    Returns:
        int: The length of the ASCII version
        
    Examples:
        >>> get_ascii_equivalent_length("café")
        4
        >>> get_ascii_equivalent_length("你好")  # Transliterates to "Ni Hao "
        7
    """
    return len(unidecode(text))


def analyze_string(text):
    """
    Comprehensive analysis of a string's various length measurements.
    
    Args:
        text (str): The string to analyze
        
    Returns:
        dict: Dictionary containing all measurements
        
    Examples:
        >>> result = analyze_string("你好")
        >>> print(result['display_width'])
        4
    """
    return {
        'text': text,
        'character_count': get_character_count(text),
        'display_width': get_display_length(text),
        'byte_length_utf8': get_byte_length(text),
        'ascii_equivalent': unidecode(text),
        'ascii_length': get_ascii_equivalent_length(text),
        'has_wide_chars': any(wcwidth(c) == 2 for c in text if wcwidth(c) is not None),
        'has_zero_width_chars': any(wcwidth(c) == 0 for c in text if wcwidth(c) is not None)
    }


def format_with_padding(text, width, align='left'):
    """
    Format a string with proper padding considering international characters.
    
    Args:
        text (str): The text to format
        width (int): The desired display width
        align (str): 'left', 'right', or 'center'
        
    Returns:
        str: The formatted string
        
    Examples:
        >>> format_with_padding("你好", 10, 'left')
        '你好      '  # Properly accounts for wide characters
    """
    display_width = get_display_length(text)
    padding_needed = width - display_width
    
    if padding_needed <= 0:
        return text
    
    if align == 'left':
        return text + ' ' * padding_needed
    elif align == 'right':
        return ' ' * padding_needed + text
    elif align == 'center':
        left_padding = padding_needed // 2
        right_padding = padding_needed - left_padding
        return ' ' * left_padding + text + ' ' * right_padding
    else:
        raise ValueError("align must be 'left', 'right', or 'center'")


# Example usage and testing
if __name__ == "__main__":
    test_strings = [
        "Hello World",           # ASCII
        "你好世界",              # Chinese
        "こんにちは",            # Japanese
        "مرحبا",                # Arabic
        "🌍🌎🌏",               # Emojis
        "café",                  # Accented
        "👨‍👩‍👧‍👦",               # Complex emoji
    ]
    
    print("String Length Analysis for International Characters")
    print("=" * 70)
    print(f"{'String':<15} {'Chars':<5} {'Display':<7} {'Bytes':<5} {'ASCII':<10}")
    print("-" * 70)
    
    for text in test_strings:
        analysis = analyze_string(text)
        print(f"{text:<15} {analysis['character_count']:<5} "
              f"{analysis['display_width']:<7} {analysis['byte_length_utf8']:<5} "
              f"{analysis['ascii_equivalent'][:10]:<10}")
    
    print("\nFormatting Example (proper alignment):")
    print("-" * 40)
    for text in ["Hello", "你好", "🌍👋"]:
        formatted = format_with_padding(text, 15, 'left')
        print(f"'{formatted}' (display width: {get_display_length(text)})")