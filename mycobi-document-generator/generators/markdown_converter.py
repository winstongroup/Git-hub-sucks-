"""
Markdown to Word Converter
Convert Markdown files to professionally styled MYCOBI Word documents
"""

import re
from pathlib import Path
from generators.word_generator import WordGenerator


class MarkdownConverter:
    """Convert Markdown files to MYCOBI-branded Word documents"""
    
    def __init__(self, color_scheme='executive'):
        """
        Initialize Markdown converter
        
        Args:
            color_scheme (str): Color scheme to use
        """
        self.generator = WordGenerator(color_scheme)
        self.current_list_items = []
    
    def convert_file(self, markdown_file, title=None, include_date=True):
        """
        Convert a Markdown file to a Word document
        
        Args:
            markdown_file (str or Path): Path to markdown file
            title (str): Optional title to add at the top (if None, uses first H1)
            include_date (bool): Whether to include date in title
        
        Returns:
            WordGenerator: Generator with converted content
        """
        markdown_file = Path(markdown_file)
        
        if not markdown_file.exists():
            raise FileNotFoundError(f"Markdown file not found: {markdown_file}")
        
        # Read markdown content
        with open(markdown_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return self.convert_string(content, title, include_date)
    
    def convert_string(self, markdown_text, title=None, include_date=True):
        """
        Convert a Markdown string to a Word document
        
        Args:
            markdown_text (str): Markdown content
            title (str): Optional title to add at the top
            include_date (bool): Whether to include date in title
        
        Returns:
            WordGenerator: Generator with converted content
        """
        lines = markdown_text.split('\n')
        
        # Add title if provided
        if title:
            self.generator.add_title(title, include_date=include_date)
            used_first_h1_as_title = True
        else:
            used_first_h1_as_title = False
        
        i = 0
        while i < len(lines):
            line = lines[i]
            
            # Skip empty lines (but preserve spacing)
            if not line.strip():
                i += 1
                continue
            
            # Check for headings
            if line.startswith('#'):
                self._flush_list()
                level, text = self._parse_heading(line)
                
                # Use first H1 as title if no title was provided
                if level == 1 and not used_first_h1_as_title and not title:
                    self.generator.add_title(text, include_date=include_date)
                    used_first_h1_as_title = True
                else:
                    self.generator.add_heading(text, level=min(level, 3))
            
            # Check for bullet lists
            elif line.strip().startswith(('- ', '* ', '+ ')):
                item = self._parse_list_item(line)
                self.current_list_items.append(item)
            
            # Check for numbered lists
            elif re.match(r'^\d+\.\s', line.strip()):
                self._flush_list()
                item = re.sub(r'^\d+\.\s', '', line.strip())
                self.current_list_items.append(item)
            
            # Check for tables
            elif '|' in line:
                self._flush_list()
                table_lines = [line]
                i += 1
                # Collect all table lines
                while i < len(lines) and '|' in lines[i]:
                    table_lines.append(lines[i])
                    i += 1
                self._parse_table(table_lines)
                continue
            
            # Check for horizontal rules
            elif re.match(r'^(\-{3,}|\*{3,}|_{3,})$', line.strip()):
                self._flush_list()
                self.generator.add_section_divider()
            
            # Check for bold/italic text or regular paragraph
            else:
                self._flush_list()
                self._parse_paragraph(line)
            
            i += 1
        
        # Flush any remaining list items
        self._flush_list()
        
        # Add footer
        self.generator.add_footer()
        
        return self.generator
    
    def _parse_heading(self, line):
        """Parse heading level and text"""
        match = re.match(r'^(#{1,6})\s+(.+)$', line)
        if match:
            level = len(match.group(1))
            text = match.group(2).strip()
            return level, text
        return 1, line.strip('#').strip()
    
    def _parse_list_item(self, line):
        """Parse a list item"""
        # Remove bullet markers (-, *, +)
        text = re.sub(r'^[\s]*[\-\*\+]\s+', '', line)
        return text.strip()
    
    def _flush_list(self):
        """Add accumulated list items to document"""
        if self.current_list_items:
            self.generator.add_bullet_list(self.current_list_items)
            self.current_list_items = []
    
    def _parse_paragraph(self, line):
        """Parse and add a paragraph with inline formatting"""
        text = line.strip()
        
        # Check for bold and italic
        has_bold = '**' in text or '__' in text
        has_italic = ('*' in text or '_' in text) and not has_bold
        
        if has_bold or has_italic:
            # For now, just remove markdown formatting
            # TODO: Implement proper inline formatting with runs
            text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)  # Bold
            text = re.sub(r'__(.+?)__', r'\1', text)      # Bold
            text = re.sub(r'\*(.+?)\*', r'\1', text)      # Italic
            text = re.sub(r'_(.+?)_', r'\1', text)        # Italic
        
        # Remove inline code formatting
        text = re.sub(r'`(.+?)`', r'\1', text)
        
        # Remove links but keep text
        text = re.sub(r'\[(.+?)\]\(.+?\)', r'\1', text)
        
        if text:
            self.generator.add_paragraph(text)
    
    def _parse_table(self, table_lines):
        """Parse and add a markdown table"""
        if len(table_lines) < 2:
            return
        
        # Parse header
        headers = [cell.strip() for cell in table_lines[0].split('|') if cell.strip()]
        
        # Skip separator line (e.g., |---|---|)
        # Parse data rows
        data = []
        for line in table_lines[2:]:
            if line.strip():
                row = [cell.strip() for cell in line.split('|') if cell.strip()]
                if row:
                    data.append(row)
        
        if data:
            self.generator.add_table(data, headers=headers)
    
    def save(self, filename):
        """
        Save the generated document
        
        Args:
            filename (str): Output filename
        
        Returns:
            Path: Path to saved file
        """
        return self.generator.save(filename)


def markdown_to_word(markdown_file, output_file=None, title=None, 
                     color_scheme='executive', include_date=True):
    """
    Convenience function to convert Markdown to Word
    
    Args:
        markdown_file (str or Path): Path to markdown file
        output_file (str): Output filename (default: same as input with .docx)
        title (str): Optional document title
        color_scheme (str): Color scheme to use
        include_date (bool): Whether to include date in title
    
    Returns:
        Path: Path to saved file
    """
    markdown_file = Path(markdown_file)
    
    if output_file is None:
        output_file = markdown_file.stem
    
    converter = MarkdownConverter(color_scheme)
    converter.convert_file(markdown_file, title, include_date)
    
    return converter.save(output_file)
