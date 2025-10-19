import pdfplumber
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI()

# Path to your PDF
pdf_path = r"C:\Users\220073\Downloads\Tipler_Llewellyn (1)-pages-2.pdf"

# Extract text from the PDF
all_text = ""
with pdfplumber.open(pdf_path) as pdf:
    for page in pdf.pages:
        all_text += page.extract_text() + "\n"

# Send the text to GPT-5 for summarization
response = client.chat.completions.create(
    model="gpt-5",
    messages=[
        {"role": "system", "content": "You are a tutor who explains content clearly and intuitively."},
        {"role": "user", "content": f'''Explain the following text. Explain it in a discovery based manner, 
        prompting thinking and not straight essays. Connect this content with things a student would already know.
        Explanation within 3 paragraphs, that reads as a script.:\n\n{all_text}'''}
    ]
)

# Print GPT-5's response
print("\n🤖 GPT-5 says:\n")
print(response.choices[0].message.content)
