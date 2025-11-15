import os
import sys
from pathlib import Path
import PyPDF2


def search_term_in_pdfs(search_term, directory=None):
    """
    Search for a term in all PDF files in a directory.
    
    Args:
        search_term (str): The term to search for
        directory (str): Directory to search in. If None, uses current script directory
    
    Returns:
        dict: Dictionary with PDF filenames as keys and list of matching pages as values
    """
    if directory is None:
        directory = os.path.dirname(os.path.abspath(__file__))
    
    if not os.path.isdir(directory):
        print(f"Error: Directory '{directory}' not found.")
        return {}
    
    search_term_lower = search_term.lower()
    results = {}
    pdf_files = list(Path(directory).glob('*.pdf'))
    
    if not pdf_files:
        print(f"No PDF files found in '{directory}'")
        return {}
    
    print(f"Searching for '{search_term}' in {len(pdf_files)} PDF file(s)...\n")
    
    for pdf_path in pdf_files:
        matching_pages = []
        
        try:
            with open(pdf_path, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                total_pages = len(pdf_reader.pages)
                
                for page_num in range(total_pages):
                    page = pdf_reader.pages[page_num]
                    text = page.extract_text()
                    
                    if search_term_lower in text.lower():
                        matching_pages.append(page_num + 1)  # Page numbers start at 1
                
                if matching_pages:
                    results[pdf_path.name] = matching_pages
                    print(f"✓ {pdf_path.name}: Found on pages {matching_pages}")
                else:
                    print(f"✗ {pdf_path.name}: Not found")
        
        except Exception as e:
            print(f"✗ {pdf_path.name}: Error reading file - {str(e)}")
    
    return results


def main():
    """Main function to run the PDF search."""
    if len(sys.argv) > 1:
        search_term = ' '.join(sys.argv[1:])
    else:
        search_term = input("Enter the term to search for: ").strip()
    
    if not search_term:
        print("Error: Please provide a search term.")
        sys.exit(1)
    
    results = search_term_in_pdfs(search_term)
    
    print("\n" + "=" * 50)
    print("SEARCH SUMMARY")
    print("=" * 50)
    print(f"Search term: '{search_term}'")
    print(f"PDFs with matches: {len(results)}")
    print("=" * 50)


if __name__ == "__main__":
    main()
    print("https://mega.nz/file/VAs31QSQ#vAY8tYQvcj_RvRC6h8udetZoKdYGfCdOmtTogIhrQ7c")
