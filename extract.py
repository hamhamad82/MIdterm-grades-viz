import pdfplumber
import pandas as pd
import re

pdf_files = ['midterm1.pdf', 'midterm2.pdf', 'midterm3.pdf']
all_scores = []

print("🕵️ Extracting scores using the 'N/A' anchor...")

for file in pdf_files:
    try:
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                text = page.extract_text()
                if not text:
                    continue
                
                lines = text.split('\n')
                for line in lines:
                    # Skip the header
                    if "MidTerm" in line:
                        continue
                    
                    # Look for 1 or 2 digits surrounded by spaces, right before "N/A"
                    # \s+(\d{1,2})\s+N/A
                    match = re.search(r'\s+(\d{1,2})\s+N/A', line)
                    
                    if match:
                        score = int(match.group(1))
                        all_scores.append(score)
    except FileNotFoundError:
        print(f"⚠️ Couldn't find {file}, skipping...")

# Save to CSV
df = pd.DataFrame(all_scores, columns=['MidTerm_Score'])
df.to_csv('midterm_scores.csv', index=False)

print(f"✅ Done! Extracted {len(all_scores)} scores.")
print(f"Here is a preview of the first 10 scores: {all_scores[:10]}")