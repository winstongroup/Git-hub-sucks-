"""
Base Generator Class
Foundation for all MYCOBI document generators
"""

from abc import ABC, abstractmethod
from datetime import datetime
from pathlib import Path
from config import MYCOBIConfig, DATE_FORMATS
from config.brand_colors import MYCOBIColors, MYCOBIColorSchemes


class BaseGenerator(ABC):
    """Abstract base class for all document generators"""
    
    def __init__(self, color_scheme='executive'):
        """
        Initialize the base generator
        
        Args:
            color_scheme (str): Color scheme to use ('executive', 'pitch', 'wellness', 'partnership')
        """
        self.config = MYCOBIConfig()
        self.colors = MYCOBIColors()
        
        # Set color scheme
        scheme_methods = {
            'executive': MYCOBIColorSchemes.executive,
            'pitch': MYCOBIColorSchemes.pitch,
            'wellness': MYCOBIColorSchemes.wellness,
            'partnership': MYCOBIColorSchemes.partnership
        }
        
        self.color_scheme = scheme_methods.get(color_scheme, MYCOBIColorSchemes.executive)()
        
        # Metadata
        self.created_date = datetime.now()
        self.author = MYCOBIConfig.AUTHOR
        
        # Ensure output directory exists
        MYCOBIConfig.ensure_directories()
    
    @abstractmethod
    def create_document(self):
        """Create the base document - must be implemented by subclasses"""
        pass
    
    @abstractmethod
    def save(self, filename):
        """Save the document - must be implemented by subclasses"""
        pass
    
    def format_date(self, date=None, format_type='medium'):
        """
        Format a date according to MYCOBI standards
        
        Args:
            date (datetime): Date to format (default: today)
            format_type (str): Format type ('short', 'medium', 'long', 'iso')
        
        Returns:
            str: Formatted date string
        """
        if date is None:
            date = self.created_date
        
        date_format = DATE_FORMATS.get(format_type, DATE_FORMATS['medium'])
        return date.strftime(date_format)
    
    def get_output_path(self, filename):
        """
        Get the full path for an output file
        
        Args:
            filename (str): Name of the output file
        
        Returns:
            Path: Full path to output file
        """
        return self.config.OUTPUT_DIR / filename
    
    def validate_filename(self, filename):
        """
        Ensure filename has proper extension
        
        Args:
            filename (str): Filename to validate
        
        Returns:
            str: Validated filename with proper extension
        """
        # To be overridden by subclasses with specific extensions
        return filename
    
    def add_metadata(self, document, title, subject=None):
        """
        Add standard metadata to a document
        
        Args:
            document: Document object
            title (str): Document title
            subject (str): Document subject/description
        """
        # To be implemented by specific document type generators
        pass
    
    def _apply_brand_styling(self):
        """Apply MYCOBI brand styling to document"""
        # To be implemented by specific generators
        pass
    
    def __repr__(self):
        return f"{self.__class__.__name__}(color_scheme={list(self.color_scheme.keys())})"
