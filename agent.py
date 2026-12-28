from google import genai


email = "Dear Sir/Madam,\n\nI hope this message finds you well. I am writing to " \
"inquire about the number of oceans on Earth." \
" Could you please provide me with the accurate information regarding this?" \
"\n\nThank you for your assistance.\n\nBest regards,\n[Mr John Doe]"

client = genai.Client()
response = client.models.generate_content(
    model = "gemini-3.5-flash-lite",
    contents = f"Could you summarize this email?\n\n{email}",
)

print(response.text)
