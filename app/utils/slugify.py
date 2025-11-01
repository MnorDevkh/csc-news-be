"""
Slug utilities for creating URL-friendly strings
"""
import re
from unidecode import unidecode

def slugify(text: str) -> str:
    """
    Create a URL-friendly slug from a string
    """
    # Convert to ASCII
    text = unidecode(text)
    
    # Convert to lowercase
    text = text.lower()
    
    # Replace spaces with hyphens
    text = re.sub(r'[\s]+', '-', text)
    
    # Remove all other special characters
    text = re.sub(r'[^\w\-]', '', text)
    
    # Remove leading/trailing hyphens
    text = text.strip('-')
    
    # Replace multiple hyphens with single hyphen
    text = re.sub(r'[\-]+', '-', text)
    
    return text