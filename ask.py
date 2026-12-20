import sys
import anthropic
from inputs import file_to_block

MODELS = {
          'opus':"claude-opus-5-5",
          'fable':"claude-fable-5-2",
          'haiku':"claude-haiku-5-5",
          'sonnet':'claude-sonnet-5-5',
         }
SEARCH_TOOL = {
    "type":"web_search_20250305",
    "name":"web_search",
    "max_uses":3,
}

client=anthropic.Anthropic()# automatically read the APi key set in setx terminal

def ask(prompt,model="haiku",search = False,files=None):
    content=[file_to_block(f) for f in (files or [])]
    content.append({"type":"text","text":prompt})
    kwargs = {}
    if search:
        kwargs["tools"] = [SEARCH_TOOL]
    response=client.messages.create(
        model=MODELS[model],
        max_tokens=2000,
        messages=[
                    {
                        "role":'user',
                         "content":content
                    }
                 ],
        **kwargs
    )
    return "".join(
        block.text for block in response.content if block.type == "text"
    )


if __name__ == "__main__":
    model = sys.argv[1]
    prompt = ' '.join(sys.argv[2:])
    print(ask(prompt,model))
