print("--------Text Analyzer------------")

text=input("Enter your Sentance : ")

# total character count
Total_count=len(text)
print("Total charachter count : " ,len(text))


# total word count
result=text.split()
total=len(result)
print("Total word count : " ,total)
 



# total vowels and consonents

vowels=0
consonents=0

for ch in text.lower():
  if ch.isalpha():
    if ch in "aeiou":
      vowels+=1
    else:
      consonents+=1



print("Total vowels count : " ,vowels)
print("Total consonents count : ", consonents)

# text to upper case 

upper=text.upper()
print("Text in Uppercase : ", upper)

lower=text.lower()
print("Text in lowercase : ", lower)


#Reverse the text

reverse=text[::-1]
print("Reverse the text :",reverse)

# character count

user=input("Enter a character : ")

if len(user) == 1:
   character_count=text.lower().count(user.lower())
   print("Total character count : ", character_count)
else:
  print("Only enter only one character")
