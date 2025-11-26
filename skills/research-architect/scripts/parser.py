#!/usr/bin/env python3
"""
Research Paper Parser using Docling

This script converts research papers (PDF, DOCX) into semantic Markdown format
with preserved mathematical equations (LaTeX) and structured tables.

Designed for the Research Architect Claude Code skill.

Author: Research Architect Skill
Version: 1.0
"""

import sys
import logging
import argparse
from pathlib import Path

try:
    from docling.document_converter import DocumentConverter, PdfFormatOption
    from docling.datamodel.pipeline_options import PdfPipelineOptions
    from docling.datamodel.base_models import InputFormat
except ImportError:
    print("ERROR: Docling library not found.", file=sys.stderr)
    print("Please install dependencies: pip install -r requirements.txt", file=sys.stderr)
    sys.exit(1)


# Configure logging to suppress non-critical warnings
logging.basicConfig(
    level=logging.ERROR,
    format='%(levelname)s: %(message)s'
)


def parse_document(file_path: str, verbose: bool = False) -> str:
    """
    Parse a research paper using Docling with advanced semantic extraction.

    Args:
        file_path: Path to the document (PDF, DOCX, TXT)
        verbose: Enable verbose logging for debugging

    Returns:
        Markdown string with embedded LaTeX equations and structured tables

    Raises:
        FileNotFoundError: If the file doesn't exist
        ValueError: If the file format is unsupported
        Exception: For parsing errors
    """

    # Validate file exists
    doc_path = Path(file_path)
    if not doc_path.exists():
        raise FileNotFoundError(f"Document not found: {file_path}")

    if not doc_path.is_file():
        raise ValueError(f"Path is not a file: {file_path}")

    # Validate file extension
    supported_formats = {'.pdf', '.docx', '.doc', '.txt', '.md'}
    if doc_path.suffix.lower() not in supported_formats:
        raise ValueError(
            f"Unsupported file format: {doc_path.suffix}\n"
            f"Supported formats: {', '.join(supported_formats)}"
        )

    if verbose:
        logging.getLogger().setLevel(logging.INFO)
        logging.info(f"Processing document: {file_path}")
        logging.info(f"File size: {doc_path.stat().st_size / 1024:.2f} KB")

    try:
        # Configure PDF pipeline options for deep research paper analysis
        pipeline_options = PdfPipelineOptions()

        # CRITICAL: Enable formula enrichment to extract LaTeX from equations
        # This uses specialized models to transcribe visual equations into LaTeX strings
        pipeline_options.do_formula_enrichment = True

        # CRITICAL: Enable table structure recovery
        # Uses vision models to reconstruct exact row/column structure
        pipeline_options.do_table_structure = True

        # Enable code enrichment to identify code snippets in papers
        # Wraps them in Markdown code fences to prevent confusion
        pipeline_options.do_code_enrichment = True

        # Disable image generation to optimize token usage
        # We only want text descriptions (captions), not binary image data
        pipeline_options.generate_picture_images = False

        if verbose:
            logging.info("Pipeline options configured:")
            logging.info(f"  - Formula enrichment: {pipeline_options.do_formula_enrichment}")
            logging.info(f"  - Table structure: {pipeline_options.do_table_structure}")
            logging.info(f"  - Code enrichment: {pipeline_options.do_code_enrichment}")

        # Initialize DocumentConverter with PDF-specific options
        converter = DocumentConverter(
            format_options={
                InputFormat.PDF: PdfFormatOption(pipeline_options=pipeline_options)
            }
        )

        if verbose:
            logging.info("Starting document conversion...")

        # Convert the document
        # This automatically detects the input format and applies appropriate parsing
        result = converter.convert(file_path)

        if verbose:
            logging.info("Conversion complete. Exporting to Markdown...")

        # Export to Markdown with embedded LaTeX
        # This is the "product" that the Research Architect agent consumes
        markdown_output = result.document.export_to_markdown()

        if not markdown_output or len(markdown_output.strip()) == 0:
            raise ValueError(
                "Parser produced empty output. Possible causes:\n"
                "  1. Document is scanned/image-based (poor OCR quality)\n"
                "  2. Document is encrypted or corrupted\n"
                "  3. Unsupported PDF structure\n"
                "Suggestion: Try a text-based PDF or enable OCR mode."
            )

        if verbose:
            logging.info(f"Export successful. Output length: {len(markdown_output)} characters")
            logging.info(f"Estimated tokens: ~{len(markdown_output.split())}")

        return markdown_output

    except Exception as e:
        logging.error(f"Parsing failed: {str(e)}")
        raise


def main():
    """
    Main entry point for the parser script.

    Usage:
        python parser.py <path_to_document> [--verbose]

    Examples:
        python parser.py deepseek_v3.pdf
        python parser.py research_paper.docx --verbose
    """

    parser = argparse.ArgumentParser(
        description='Parse research papers into semantic Markdown using Docling',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python parser.py paper.pdf
  python parser.py paper.docx --verbose

Supported formats: PDF, DOCX, TXT

For the Research Architect skill, this script is automatically invoked by Claude Code.
Manual usage is primarily for testing and debugging.
        """
    )

    parser.add_argument(
        'document_path',
        help='Path to the research paper (PDF, DOCX, or TXT)'
    )

    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output for debugging'
    )

    parser.add_argument(
        '--version',
        action='version',
        version='Research Paper Parser v1.0 (Docling-powered)'
    )

    args = parser.parse_args()

    try:
        # Parse the document
        markdown = parse_document(args.document_path, verbose=args.verbose)

        # Output to stdout for Claude Code to capture
        print(markdown)

        # Success
        sys.exit(0)

    except FileNotFoundError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    except ValueError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    except Exception as e:
        print(f"ERROR: Unexpected error during parsing: {e}", file=sys.stderr)
        print("\nIf this is a dependency issue, try:", file=sys.stderr)
        print("  pip install -r requirements.txt", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
