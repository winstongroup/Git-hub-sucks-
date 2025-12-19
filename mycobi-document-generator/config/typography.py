"""
MYCOBI Typography Configuration
Font specifications and text styling standards
"""

from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH


class MYCOBIFonts:
    """MYCOBI brand typography standards"""
    
    # Primary Fonts
    PRIMARY = "Calibri"           # Professional, clean
    SECONDARY = "Arial"           # Universal fallback
    HEADING = "Calibri"           # Headings
    BODY = "Calibri"              # Body text
    
    # Font Sizes (in points)
    TITLE = Pt(28)                # Document title
    HEADING_1 = Pt(22)            # Main section headings
    HEADING_2 = Pt(18)            # Sub-section headings
    HEADING_3 = Pt(14)            # Tertiary headings
    BODY_TEXT = Pt(11)            # Regular body text
    CAPTION = Pt(9)               # Captions, footnotes
    TABLE_TEXT = Pt(10)           # Table content
    
    @staticmethod
    def get_font_size(level='body'):
        """Get font size for specific text level"""
        sizes = {
            'title': MYCOBIFonts.TITLE,
            'h1': MYCOBIFonts.HEADING_1,
            'h2': MYCOBIFonts.HEADING_2,
            'h3': MYCOBIFonts.HEADING_3,
            'body': MYCOBIFonts.BODY_TEXT,
            'caption': MYCOBIFonts.CAPTION,
            'table': MYCOBIFonts.TABLE_TEXT
        }
        return sizes.get(level, MYCOBIFonts.BODY_TEXT)


class MYCOBITextStyles:
    """Pre-configured text styles for consistent formatting"""
    
    @staticmethod
    def title_style():
        """Style configuration for document titles"""
        return {
            'font_name': MYCOBIFonts.HEADING,
            'font_size': MYCOBIFonts.TITLE,
            'bold': True,
            'color': None,  # Will be set by color scheme
            'alignment': WD_ALIGN_PARAGRAPH.CENTER
        }
    
    @staticmethod
    def heading_1_style():
        """Style configuration for H1 headings"""
        return {
            'font_name': MYCOBIFonts.HEADING,
            'font_size': MYCOBIFonts.HEADING_1,
            'bold': True,
            'color': None,  # Will be set by color scheme
            'alignment': WD_ALIGN_PARAGRAPH.LEFT
        }
    
    @staticmethod
    def heading_2_style():
        """Style configuration for H2 headings"""
        return {
            'font_name': MYCOBIFonts.HEADING,
            'font_size': MYCOBIFonts.HEADING_2,
            'bold': True,
            'color': None,
            'alignment': WD_ALIGN_PARAGRAPH.LEFT
        }
    
    @staticmethod
    def body_style():
        """Style configuration for body text"""
        return {
            'font_name': MYCOBIFonts.BODY,
            'font_size': MYCOBIFonts.BODY_TEXT,
            'bold': False,
            'color': None,
            'alignment': WD_ALIGN_PARAGRAPH.LEFT
        }
    
    @staticmethod
    def caption_style():
        """Style configuration for captions"""
        return {
            'font_name': MYCOBIFonts.BODY,
            'font_size': MYCOBIFonts.CAPTION,
            'bold': False,
            'italic': True,
            'color': None,
            'alignment': WD_ALIGN_PARAGRAPH.CENTER
        }


# Line spacing standards
LINE_SPACING = {
    'single': 1.0,
    'standard': 1.15,
    'double': 2.0,
    'heading': 1.0,
    'body': 1.15
}

# Paragraph spacing standards (in points)
PARAGRAPH_SPACING = {
    'before_heading': Pt(12),
    'after_heading': Pt(6),
    'before_body': Pt(0),
    'after_body': Pt(6)
}
