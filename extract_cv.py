import base64
import re

with open('index.html', encoding='utf-8') as f:
    html = f.read()

m = re.search(r'const cvB64 = "(.*?)"', html)
if m:
    pdf_bytes = base64.b64decode(m.group(1))
    with open('cv.pdf', 'wb') as f:
        f.write(pdf_bytes)
    print("PDF saved as cv.pdf")
else:
    print("Could not find cvB64")
