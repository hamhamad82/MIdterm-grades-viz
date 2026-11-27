import pdfplumber

# Let's just test the first file
file = 'midterm1.pdf'

with pdfplumber.open(file) as pdf:
    page = pdf.pages[0]
    
    # Try 1: Standard text extraction
    text = page.extract_text()
    
    print("--- DIAGNOSTIC START ---")
    if not text:
        print("❌ NO TEXT FOUND. This PDF is probably a scanned image. We will need OCR (like pytesseract).")
    else:
        print("✅ Text found! Here are the first 10 lines Python sees:\n")
        lines = text.split('\n')
        for line in lines[:10]:
            # We'll print the line and put brackets around it so we can see trailing spaces
            print(f"[{line}]") 
    print("--- DIAGNOSTIC END ---")