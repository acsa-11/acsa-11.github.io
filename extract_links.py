from pypdf import PdfReader

reader = PdfReader("cv.pdf")
for i, page in enumerate(reader.pages):
    if "/Annots" in page:
        for annot in page["/Annots"]:
            obj = annot.get_object()
            if "/A" in obj and "/URI" in obj["/A"]:
                print(f"Page {i}: {obj['/A']['/URI']}")
