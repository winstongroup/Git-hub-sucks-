"""
Word Document Generator
Create professionally branded Word documents for MYCOBI
"""

from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

from generators.base_generator import BaseGenerator
from config.typography import MYCOBIFonts, MYCOBITextStyles, LINE_SPACING, PARAGRAPH_SPACING


class WordGenerator(BaseGenerator):
    """Generate branded Word documents"""
    
    def __init__(self, color_scheme='executive'):
        """
        Initialize Word generator
        
        Args:
            color_scheme (str): Color scheme to use
        """
        super().__init__(color_scheme)
        self.document = None
        self.create_document()
    
    def create_document(self):
        """Create a new Word document with MYCOBI branding"""
        self.document = Document()
        
        # Set page margins
        sections = self.document.sections
        for section in sections:
            section.top_margin = Inches(self.config.MARGINS['top'])
            section.bottom_margin = Inches(self.config.MARGINS['bottom'])
            section.left_margin = Inches(self.config.MARGINS['left'])
            section.right_margin = Inches(self.config.MARGINS['right'])
        
        return self.document
    
    def add_title(self, text, include_date=True):
        """
        Add a title to the document
        
        Args:
            text (str): Title text
            include_date (bool): Whether to include date below title
        """
        # Add title
        title = self.document.add_heading(text, level=0)
        title_format = title.paragraph_format
        title_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        title_format.space_after = Pt(6)
        
        # Style the title
        for run in title.runs:
            run.font.name = MYCOBIFonts.HEADING
            run.font.size = MYCOBIFonts.TITLE
            run.font.color.rgb = self.color_scheme['primary']
            run.font.bold = True
        
        # Add date if requested
        if include_date:
            date_para = self.document.add_paragraph(self.format_date())
            date_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in date_para.runs:
                run.font.name = MYCOBIFonts.BODY
                run.font.size = MYCOBIFonts.BODY_TEXT
                run.font.color.rgb = self.color_scheme['text']
            date_para.paragraph_format.space_after = Pt(24)
    
    def add_heading(self, text, level=1):
        """
        Add a heading to the document
        
        Args:
            text (str): Heading text
            level (int): Heading level (1, 2, or 3)
        """
        heading = self.document.add_heading(text, level=level)
        heading_format = heading.paragraph_format
        heading_format.space_before = PARAGRAPH_SPACING['before_heading']
        heading_format.space_after = PARAGRAPH_SPACING['after_heading']
        
        # Style based on level
        color = self.color_scheme['primary'] if level == 1 else self.color_scheme['secondary']
        font_size = MYCOBIFonts.get_font_size(f'h{level}')
        
        for run in heading.runs:
            run.font.name = MYCOBIFonts.HEADING
            run.font.size = font_size
            run.font.color.rgb = color
            run.font.bold = True
        
        return heading
    
    def add_paragraph(self, text, style='body', bold=False, italic=False):
        """
        Add a paragraph to the document
        
        Args:
            text (str): Paragraph text
            style (str): Text style ('body', 'caption')
            bold (bool): Make text bold
            italic (bool): Make text italic
        """
        para = self.document.add_paragraph(text)
        para_format = para.paragraph_format
        para_format.space_after = PARAGRAPH_SPACING['after_body']
        para_format.line_spacing = LINE_SPACING['body']
        
        for run in para.runs:
            run.font.name = MYCOBIFonts.BODY
            run.font.size = MYCOBIFonts.BODY_TEXT
            run.font.color.rgb = self.color_scheme['text']
            run.font.bold = bold
            run.font.italic = italic
        
        return para
    
    def add_bullet_list(self, items, indent_level=0):
        """
        Add a bulleted list to the document
        
        Args:
            items (list): List of items to add
            indent_level (int): Indentation level
        """
        for item in items:
            para = self.document.add_paragraph(item, style='List Bullet')
            para.paragraph_format.left_indent = Inches(0.5 * (indent_level + 1))
            
            for run in para.runs:
                run.font.name = MYCOBIFonts.BODY
                run.font.size = MYCOBIFonts.BODY_TEXT
                run.font.color.rgb = self.color_scheme['text']
        
        return para
    
    def add_table(self, data, headers=None, style='Medium Grid 1 Accent 1'):
        """
        Add a table to the document
        
        Args:
            data (list): List of lists containing table data
            headers (list): Optional list of header labels
            style (str): Table style name
        """
        # Determine table dimensions
        num_cols = len(data[0]) if data else 0
        num_rows = len(data) + (1 if headers else 0)
        
        # Create table
        table = self.document.add_table(rows=num_rows, cols=num_cols)
        table.style = style
        
        # Add headers if provided
        row_offset = 0
        if headers:
            header_cells = table.rows[0].cells
            for i, header in enumerate(headers):
                cell = header_cells[i]
                cell.text = header
                
                # Style header
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.name = MYCOBIFonts.BODY
                        run.font.size = MYCOBIFonts.TABLE_TEXT
                        run.font.bold = True
                        run.font.color.rgb = self.colors.WHITE
            row_offset = 1
        
        # Add data
        for i, row_data in enumerate(data):
            row_cells = table.rows[i + row_offset].cells
            for j, cell_data in enumerate(row_data):
                cell = row_cells[j]
                cell.text = str(cell_data)
                
                # Style cell
                for paragraph in cell.paragraphs:
                    for run in paragraph.runs:
                        run.font.name = MYCOBIFonts.BODY
                        run.font.size = MYCOBIFonts.TABLE_TEXT
                        run.font.color.rgb = self.color_scheme['text']
        
        # Add spacing after table
        self.document.add_paragraph()
        
        return table
    
    def add_page_break(self):
        """Add a page break"""
        self.document.add_page_break()
    
    def add_section_divider(self):
        """Add a visual section divider"""
        para = self.document.add_paragraph()
        para.paragraph_format.space_before = Pt(12)
        para.paragraph_format.space_after = Pt(12)
        
        # Add horizontal line
        run = para.add_run()
        run.text = "─" * 80
        run.font.color.rgb = self.color_scheme['accent']
        run.font.size = Pt(8)
    
    def add_footer(self, text=None):
        """
        Add a footer to all pages
        
        Args:
            text (str): Footer text (default: company info)
        """
        section = self.document.sections[0]
        footer = section.footer
        
        footer_text = text or f"{self.config.COMPANY_NAME} | {self.config.WEBSITE}"
        footer_para = footer.paragraphs[0]
        footer_para.text = footer_text
        footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        for run in footer_para.runs:
            run.font.name = MYCOBIFonts.BODY
            run.font.size = MYCOBIFonts.CAPTION
            run.font.color.rgb = self.color_scheme['text']
    
    def add_metadata(self, title, subject=None):
        """
        Add document metadata
        
        Args:
            title (str): Document title
            subject (str): Document subject
        """
        core_props = self.document.core_properties
        core_props.title = title
        core_props.author = self.author
        core_props.created = self.created_date
        
        if subject:
            core_props.subject = subject
        
        core_props.category = self.config.CATEGORY
        core_props.comments = f"Generated by MYCOBI Document Generator"
    
    def save(self, filename):
        """
        Save the document
        
        Args:
            filename (str): Output filename
        """
        # Ensure .docx extension
        if not filename.endswith('.docx'):
            filename += '.docx'
        
        output_path = self.get_output_path(filename)
        self.document.save(output_path)
        
        return output_path
    
    def validate_filename(self, filename):
        """Ensure filename has .docx extension"""
        if not filename.endswith('.docx'):
            return filename + '.docx'
        return filename
