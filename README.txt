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

I install some 3 dpendacies by running the command pip install python-docx reportlab openpyxl
python-docs writes docs files
reportlabs writes pdfs 
and openpyxl writes excel
you can always confirm by using the pip show <dependancy/> command
I set up my workspace in console.cloud.google.com and set up an account enables googl workspace apps and saved the credentials in credentials.json and put thm in gitignore to protect them

I then installed some libraries by running the command pip install google-api-python-client google-auth-oauthlib google-auth-httplib2
in console.cloud.google.com create a workspace and a client with an oAuth as a dsktop app and download the credentials.json and run the script test_google.py  to get token.json and storre them in gitignore to avoid them being pushed into github
confirm installation by running the pip show command on each of the dependancies created
