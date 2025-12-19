#!/usr/bin/env python3
"""
MYCOBI Quick Markdown Converter
Usage: python convert.py your_file.md [output_name] [color_scheme]
"""

import sys
from pathlib import Path

# Add parent directory for imports if running from root
sys.path.insert(0, str(Path(__file__).parent))

from generators.markdown_converter import markdown_to_word


def main():
    """Quick converter script"""
    
    if len(sys.argv) < 2:
        print("Usage: python convert.py <markdown_file> [output_name] [color_scheme]")
        print("\nColor schemes: executive (default), pitch, wellness, partnership")
        print("\nExample:")
        print("  python convert.py my_doc.md")
        print("  python convert.py my_doc.md Custom_Name executive")
        return
    
    markdown_file = sys.argv[1]
    output_name = sys.argv[2] if len(sys.argv) > 2 else None
    color_scheme = sys.argv[3] if len(sys.argv) > 3 else 'executive'
    
    if not Path(markdown_file).exists():
        print(f"❌ Error: File not found: {markdown_file}")
        return
    
    print(f"📄 Converting: {markdown_file}")
    print(f"🎨 Color scheme: {color_scheme}")
    
    try:
        output_path = markdown_to_word(markdown_file, output_name, color_scheme)
        print(f"✅ Success! Generated: {output_path}")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == '__main__':
    main()
