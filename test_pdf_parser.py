from pdf_parser import extract_pdf_text
from pypdf import PdfWriter
from io import BytesIO


def expect_error(pdf_data, expected_message):

    try:
        extract_pdf_text(pdf_data)

    except ValueError as error:
        assert expected_message in str(error)

    else:
        raise AssertionError("Expected error was not raised.")


# Test 1: Invalid input type

expect_error("resume.pdf", "PDF input must be bytes.")

print("PDF test 1 passed!")


# Test 2: Empty PDF

expect_error(b"", "The uploaded PDF is empty.")

print("PDF test 2 passed!")


# Test 3: Oversized PDF

large_file = b"x" * (5 * 1024 * 1024 + 1)

expect_error(large_file, "5 MB")

print("PDF test 3 passed!")


# Test 4: Corrupted PDF

expect_error(
    b"This is not a valid PDF",
    "Unable to read the uploaded PDF."
)

print("PDF test 4 passed!")


# Test 5: Blank PDF

writer = PdfWriter()
writer.add_blank_page(width=595, height=842)

buffer = BytesIO()
writer.write(buffer)

expect_error(
    buffer.getvalue(),
    "No readable text found."
)

print("PDF test 5 passed!")


# Test 6: Password-protected PDF

writer = PdfWriter()
writer.add_blank_page(width=595, height=842)
writer.encrypt("testpassword")

buffer = BytesIO()
writer.write(buffer)

expect_error(
    buffer.getvalue(),
    "Password-protected PDFs are not supported."
)

print("PDF test 6 passed!")


# Test 7: Too many pages

writer = PdfWriter()

for i in range(21):
    writer.add_blank_page(width=595, height=842)

buffer = BytesIO()
writer.write(buffer)

expect_error(
    buffer.getvalue(),
    "PDF must contain no more than 20 pages."
)

print("PDF test 7 passed!")


print("\nAll 7 PDF validation tests passed!")