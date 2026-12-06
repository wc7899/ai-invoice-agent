from reportlab.pdfgen import canvas

pdf = canvas.Canvas("empty_invoice.pdf")
pdf.save()

print("Empty PDF created!")
