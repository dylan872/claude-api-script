import argparse
from agent import run_agent
from outputs import save_docx, save_pdf, save_xlsx
from ask import MODELS

parser = argparse.ArgumentParser()
parser.add_argument("prompt", help="what you want done")
parser.add_argument("-m", "--model", default="sonnet", choices=MODELS.keys())
parser.add_argument("-f", "--files", nargs="*", default=[], help="input files")
parser.add_argument("-o", "--out", help="save result as .docx, .pdf or .xlsx")
args = parser.parse_args()

prompt = args.prompt
if args.out and args.out.endswith(".xlsx"):
    prompt += "\n\nReply with ONLY a JSON array of objects, no other text."
elif args.out:
    prompt += "\n\nPlain text only, no markdown."

result = run_agent(prompt, args.model, args.files)

if args.out and args.out.endswith(".docx"):
    save_docx(result, args.out)
elif args.out and args.out.endswith(".pdf"):
    save_pdf(result, args.out)
elif args.out and args.out.endswith(".xlsx"):
    save_xlsx(result, args.out)
else:
    print(result)