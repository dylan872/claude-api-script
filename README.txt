Steps that i did
1. i run the command setx ANTHROPIC_API_KEY "the_api_key" in the cli at the root directory, why ? i want to avoid the mistake of pushing it into github after running the setx command , you have to kill the terminal and create a new one because setx works on a new terminal
2. i run pip install anthropic
3. create a new file ask.py by running the command New-Item ask.py
4. run the command code ask.py to opem ask.py file
5. The API key usually defaults to open-router but we have to remove that by running the command in the terminal
6. you run the commands in the terminal echo $env:ANTHROPIC_BASE_URL
                                        echo $env:ANTHROPIC_AUTH_TOKEN
                                        echo $env:ANTHROPIC_API_KEY
we do this to check the environment variables in the terminal   
we remove them by running the commands Remove-Item Env:ANTHROPIC_BASE_URL -ErrorAction SilentlyContinue
                                       Remove-Item Env:ANTHROPIC_AUTH_TOKEN -ErrorAction SilentlyContinue

