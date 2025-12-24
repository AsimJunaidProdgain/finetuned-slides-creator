"""
Validate generated XML outputs for quality and schema compliance
"""

import xml.etree.ElementTree as ET
from pathlib import Path
import sys

OUTPUTS_DIR = Path("outputs")
NUM_REPORTS = 10
NUM_VARIATIONS = 10

class XMLValidator:
    """Validator for XML slide outputs"""
    
    def __init__(self):
        self.errors = []
        self.warnings = []
    
    def validate_file(self, xml_path):
        """Validate a single XML file"""
        self.errors = []
        self.warnings = []
        
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            
            # Check root element
            if root.tag != 'presentation':
                self.errors.append(f"Root element should be 'presentation', found '{root.tag}'")
                return False
            
            # Validate metadata
            self._validate_metadata(root)
            
            # Validate slides
            slides = root.findall('slide')
            if not slides:
                self.errors.append("No slides found in presentation")
                return False
            
            self._validate_slide_count(slides)
            
            for slide in slides:
                self._validate_slide(slide)
            
            return len(self.errors) == 0
            
        except ET.ParseError as e:
            self.errors.append(f"XML parse error: {e}")
            return False
        except Exception as e:
            self.errors.append(f"Validation error: {e}")
            return False
    
    def _validate_metadata(self, root):
        """Validate metadata section"""
        metadata = root.find('metadata')
        if metadata is None:
            self.errors.append("Missing <metadata> section")
            return
        
        # Check required metadata fields
        required = ['title', 'report_type', 'total_slides', 'color_scheme', 'audience']
        for field in required:
            if metadata.find(field) is None:
                self.errors.append(f"Missing required metadata field: <{field}>")
        
        # Check typography system (CRITICAL)
        typography = metadata.find('typography')
        if typography is None:
            self.errors.append("CRITICAL: Missing <typography> block in metadata")
            return
        
        # Check required typography fields
        typo_required = [
            'font_family', 'title_hero', 'title_slide', 'title_section',
            'subtitle', 'body', 'footer', 'metric_hero'
        ]
        for field in typo_required:
            elem = typography.find(field)
            if elem is None:
                self.errors.append(f"Missing typography field: <{field}>")
            elif field != 'font_family':
                # Check if it's a valid number >= 11
                try:
                    size = int(elem.text)
                    if size < 11:
                        self.errors.append(f"Font size {field} = {size} is below minimum of 11px")
                except (ValueError, TypeError):
                    self.errors.append(f"Typography field {field} has invalid numeric value")
        
        # Check footer is exactly 11
        footer_elem = typography.find('footer')
        if footer_elem is not None and footer_elem.text:
            try:
                footer_size = int(footer_elem.text)
                if footer_size != 11:
                    self.warnings.append(f"Footer size should be exactly 11px, found {footer_size}")
            except (ValueError, TypeError):
                pass
    
    def _validate_slide_count(self, slides):
        """Validate slide count is within range"""
        count = len(slides)
        if count < 10:
            self.errors.append(f"Too few slides: {count} (minimum 10 recommended)")
        elif count > 20:
            self.warnings.append(f"Many slides: {count} (maximum 20 recommended)")
    
    def _validate_slide(self, slide):
        """Validate individual slide structure"""
        # Check required attributes
        if 'number' not in slide.attrib:
            self.errors.append("Slide missing 'number' attribute")
        if 'type' not in slide.attrib:
            self.errors.append("Slide missing 'type' attribute")
        if 'template' not in slide.attrib:
            self.warnings.append("Slide missing 'template' attribute")
        
        # Check slide type is valid
        valid_types = [
            'title', 'executive_summary', 'section_divider', 'text_visual',
            'data_visualization', 'comparison', 'table_data', 'timeline',
            'process_flow', 'key_insight', 'takeaways', 'recommendations', 'closing'
        ]
        slide_type = slide.attrib.get('type', '')
        if slide_type and slide_type not in valid_types:
            self.warnings.append(f"Unknown slide type: {slide_type}")
        
        # Check for design section
        if slide.find('design') is None:
            self.warnings.append(f"Slide {slide.attrib.get('number', '?')} missing <design> section")
        
        # Check for content section
        if slide.find('content') is None:
            self.errors.append(f"Slide {slide.attrib.get('number', '?')} missing <content> section")
        
        # CRITICAL: Check for size attributes in content (should not exist)
        self._check_no_size_attributes(slide)
    
    def _check_no_size_attributes(self, slide):
        """Check that content elements don't have size attributes"""
        slide_num = slide.attrib.get('number', '?')
        content = slide.find('content')
        if content is None:
            return
        
        # Elements that should NOT have size attributes
        forbidden_size_elements = ['title', 'subtitle', 'body', 'text', 'point', 'label', 'caption']
        
        for elem in content.iter():
            if elem.tag in forbidden_size_elements and 'size' in elem.attrib:
                self.errors.append(
                    f"Slide {slide_num}: <{elem.tag}> has 'size' attribute. "
                    f"Sizes must come from typography block only!"
                )
    
    def get_report(self):
        """Get validation report"""
        return {
            'errors': self.errors,
            'warnings': self.warnings,
            'valid': len(self.errors) == 0
        }

def validate_all_outputs():
    """Validate all generated XML outputs"""
    print("="*70)
    print("XML Output Validation")
    print("="*70)
    
    if not OUTPUTS_DIR.exists():
        print(f"Output directory not found: {OUTPUTS_DIR}")
        return
    
    validator = XMLValidator()
    
    total_files = 0
    valid_files = 0
    files_with_errors = 0
    files_with_warnings = 0
    
    all_errors = []
    all_warnings = []
    
    for report_num in range(1, NUM_REPORTS + 1):
        report_dir = OUTPUTS_DIR / f"report{report_num}"
        
        if not report_dir.exists():
            continue
        
        print(f"\nValidating Report {report_num}:")
        print("-" * 50)
        
        for var_num in range(1, NUM_VARIATIONS + 1):
            output_file = report_dir / f"report_{report_num}_output_{var_num:02d}.xml"
            
            if not output_file.exists():
                continue
            
            total_files += 1
            
            # Validate file
            is_valid = validator.validate_file(output_file)
            report = validator.get_report()
            
            if is_valid:
                valid_files += 1
                if report['warnings']:
                    files_with_warnings += 1
                    print(f"  ⚠ Variation {var_num:02d}: Valid with {len(report['warnings'])} warnings")
                else:
                    print(f"  ✓ Variation {var_num:02d}: Valid")
            else:
                files_with_errors += 1
                print(f"  ✗ Variation {var_num:02d}: INVALID - {len(report['errors'])} errors")
                
                # Show first few errors
                for error in report['errors'][:3]:
                    print(f"      • {error}")
                if len(report['errors']) > 3:
                    print(f"      ... and {len(report['errors']) - 3} more errors")
            
            all_errors.extend(report['errors'])
            all_warnings.extend(report['warnings'])
    
    # Summary
    print("\n" + "="*70)
    print("VALIDATION SUMMARY")
    print("="*70)
    print(f"Total files validated: {total_files}")
    print(f"Valid files: {valid_files}")
    print(f"Files with errors: {files_with_errors}")
    print(f"Files with warnings only: {files_with_warnings}")
    print(f"\nTotal errors found: {len(all_errors)}")
    print(f"Total warnings found: {len(all_warnings)}")
    
    if files_with_errors == 0:
        print("\n✓ All files are valid!")
    else:
        print(f"\n⚠ {files_with_errors} files have errors and need review")
    
    # Show common error types
    if all_errors:
        print("\n" + "="*70)
        print("COMMON ERRORS")
        print("="*70)
        
        # Count error types
        error_types = {}
        for error in all_errors:
            # Extract error type (first part before colon)
            error_type = error.split(':')[0] if ':' in error else error[:50]
            error_types[error_type] = error_types.get(error_type, 0) + 1
        
        # Show top 10
        sorted_errors = sorted(error_types.items(), key=lambda x: x[1], reverse=True)
        for error_type, count in sorted_errors[:10]:
            print(f"  {count:3d}× {error_type}")
    
    return {
        'total': total_files,
        'valid': valid_files,
        'errors': files_with_errors,
        'warnings_only': files_with_warnings
    }

def validate_single_file(file_path):
    """Validate a single XML file and show detailed report"""
    validator = XMLValidator()
    
    print(f"Validating: {file_path}")
    print("="*70)
    
    is_valid = validator.validate_file(Path(file_path))
    report = validator.get_report()
    
    if report['errors']:
        print("\nERRORS:")
        for i, error in enumerate(report['errors'], 1):
            print(f"  {i}. {error}")
    
    if report['warnings']:
        print("\nWARNINGS:")
        for i, warning in enumerate(report['warnings'], 1):
            print(f"  {i}. {warning}")
    
    if is_valid:
        print("\n✓ File is valid!")
    else:
        print("\n✗ File has errors!")
    
    return is_valid

if __name__ == "__main__":
    if len(sys.argv) > 1:
        # Validate specific file
        validate_single_file(sys.argv[1])
    else:
        # Validate all outputs
        validate_all_outputs()

