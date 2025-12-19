"""
MYCOBI Brand Colors Configuration
All official brand colors with RGB and HEX values
"""

from docx.shared import RGBColor


class MYCOBIColors:
    """MYCOBI brand color palette"""
    
    # Primary Brand Colors
    GOLD = RGBColor(212, 160, 23)           # #D4A017 - Primary brand color
    DARK_GRAY = RGBColor(51, 51, 51)        # #333333 - Primary text
    
    # Secondary Brand Colors
    NAVY_BLUE = RGBColor(30, 58, 138)       # #1E3A8A - Trust, stability
    TEAL = RGBColor(0, 163, 181)            # #00A3B5 - Innovation, growth
    SAGE_GREEN = RGBColor(168, 181, 162)    # #A8B5A2 - Wellness, balance
    
    # Accent Colors
    LIGHT_GOLD = RGBColor(234, 197, 99)     # #EAC563 - Lighter gold variant
    DEEP_BLUE = RGBColor(15, 23, 42)        # #0F172A - Deep backgrounds
    
    # Neutral Colors
    WHITE = RGBColor(255, 255, 255)         # #FFFFFF
    LIGHT_GRAY = RGBColor(243, 244, 246)    # #F3F4F6
    MEDIUM_GRAY = RGBColor(156, 163, 175)   # #9CA3AF
    BLACK = RGBColor(0, 0, 0)               # #000000


class MYCOBIColorSchemes:
    """Pre-defined color schemes for different document types"""
    
    @staticmethod
    def executive():
        """Professional executive documents"""
        return {
            'primary': MYCOBIColors.GOLD,
            'secondary': MYCOBIColors.NAVY_BLUE,
            'text': MYCOBIColors.DARK_GRAY,
            'accent': MYCOBIColors.TEAL
        }
    
    @staticmethod
    def pitch():
        """Investor pitch materials"""
        return {
            'primary': MYCOBIColors.NAVY_BLUE,
            'secondary': MYCOBIColors.GOLD,
            'text': MYCOBIColors.DARK_GRAY,
            'accent': MYCOBIColors.TEAL
        }
    
    @staticmethod
    def wellness():
        """Wellness and product-focused documents"""
        return {
            'primary': MYCOBIColors.SAGE_GREEN,
            'secondary': MYCOBIColors.GOLD,
            'text': MYCOBIColors.DARK_GRAY,
            'accent': MYCOBIColors.TEAL
        }
    
    @staticmethod
    def partnership():
        """Partnership and collaboration documents"""
        return {
            'primary': MYCOBIColors.TEAL,
            'secondary': MYCOBIColors.GOLD,
            'text': MYCOBIColors.DARK_GRAY,
            'accent': MYCOBIColors.NAVY_BLUE
        }


# HEX color values for reference
MYCOBI_HEX_COLORS = {
    'gold': '#D4A017',
    'dark_gray': '#333333',
    'navy_blue': '#1E3A8A',
    'teal': '#00A3B5',
    'sage_green': '#A8B5A2',
    'light_gold': '#EAC563',
    'deep_blue': '#0F172A',
    'white': '#FFFFFF',
    'light_gray': '#F3F4F6',
    'medium_gray': '#9CA3AF',
    'black': '#000000'
}
