letter='''DEAR <|name|>,
greeting from xyz company,I'm happy to tell you that
you are selected!
Thanku and Regards
date:<|date|> '''
name=input("enter the name:")
date=input("enter the date:")
letter=letter.replace("<|name|>",name)
letter=letter.replace("<|date|>",date)
print(letter)