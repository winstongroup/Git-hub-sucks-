"""
MYCOBI Document Configuration
Global settings and constants for document generation
"""

from pathlib import Path


class MYCOBIConfig:
    """Global configuration for MYCOBI document generation"""
    
    # Company Information
    COMPANY_NAME = "MYCOBI"
    COMPANY_TAGLINE = "Transforming Lives Through Personalized Wellness"
    WEBSITE = "www.mycobi.com"
    
    # Document Metadata
    AUTHOR = "MYCOBI Team"
    CATEGORY = "Business Document"
    
    # File Paths
    BASE_DIR = Path(__file__).parent.parent
    ASSETS_DIR = BASE_DIR / "assets"
    LOGOS_DIR = ASSETS_DIR / "logos"
    FONTS_DIR = ASSETS_DIR / "fonts"
    OUTPUT_DIR = BASE_DIR / "output"
    TEMPLATES_DIR = BASE_DIR / "templates"
    
    # Document Margins (in inches)
    MARGINS = {
        'top': 1.0,
        'bottom': 1.0,
        'left': 1.0,
        'right': 1.0
    }
    
    # Page Settings
    PAGE_WIDTH = 8.5   # inches
    PAGE_HEIGHT = 11.0  # inches (US Letter)
    
    @classmethod
    def ensure_directories(cls):
        """Ensure all required directories exist"""
        for directory in [cls.ASSETS_DIR, cls.LOGOS_DIR, cls.FONTS_DIR, 
                         cls.OUTPUT_DIR, cls.TEMPLATES_DIR]:
            directory.mkdir(parents=True, exist_ok=True)


# Document Types
DOCUMENT_TYPES = {
    'business_case': 'Business Case',
    'pitch_deck': 'Pitch Deck',
    'partnership_proposal': 'Partnership Proposal',
    'executive_summary': 'Executive Summary',
    'one_pager': 'One Pager',
    'financial_report': 'Financial Report'
}

# Date Formats
DATE_FORMATS = {
    'short': '%m/%d/%Y',           # 12/19/2025
    'medium': '%B %d, %Y',         # December 19, 2025
    'long': '%A, %B %d, %Y',       # Thursday, December 19, 2025
    'iso': '%Y-%m-%d'              # 2025-12-19
}
