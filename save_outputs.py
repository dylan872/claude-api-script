from ask import ask
from outputs import save_docx,save_pdf,save_xlsx

text=ask("Write a short 3 paragraph summary of how TOTP works. Plain text only , no markdown")
save_docx(text,"totp.docx")
save_pdf(text,"totp.pdf")

data=ask(
    "List top 5 Kenyan banks with the year they were founded"
    "Reply with only a JSON array of objects with keys 'bank' and 'year'"
)
save_xlsx(data,"banks.xlsx")