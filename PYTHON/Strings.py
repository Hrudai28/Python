# 1. Different ways creating a string 
S = 'JALA'
print(S)            #Single quotes

A = "Hello"
print(A)            #Double quotes

B = '''This is a Multi-line string'''
print(B)            #Triple quotes

C = 'Hello' + ' ' + 'World'
print(C)            #Concatenation

D = 'JALA!' * 4
print(D)


# 2. Concatenating two strings using + operator 
Str1 = "JALA"
Str2 = "Academy"
print("The Final string is:", Str1+" "+Str2)


# 3. Finding the length of the string 
Str = "Iam a recent graduate"
count = 0
for ch in Str:
    count+=1
print("The Length of the String is:", count)


# 4. Extract a string using Substring 
Str = "Hello World!"
sub = Str[0:9]
print(sub)


# 5. Searching in strings using index() 
Str1 = "Hello World!"
Str2 = "Hell"
Str3 = "Wo"
print("The position of Hell:",Str1.index(Str2))
print("The position of Wo:", Str1.index(Str3))
print()


# 6. Matching a String Against a Regular Expression With matches() 
import re
Substr = 'Half-Blooded'
str6 = 'Half-Blooded Prince is here'
print(re.match(Substr,str6))
print()

# 7. Comparing strings 
S1 = "ITADORI YUJI"
S2 = "ITADORI YUJI"
S3 = "itadori yuji"
print(S3==S2)
print(S1==S2)
print(S1!=S2)
print(S1!=S3)


# 8. startsWith(), endsWith() and compareTo() 
Str = "Tony Stark"
print(Str.startswith("Tony"))
print(Str.endswith("Stark"))
def com(str1,str2):
    if str1 == str2:
        return 0
    elif str1 > str2:
        return 1
    else:
        return -1
print(com("Apple","Banana"))
print(com("Banana","Apple"))
print(com("Grape","Grape"))
        
        
# 9. Trimming strings with strip() 
Text = "    Ryomen Sukuna    "
trimmed_text = Text.strip()
print("Before strip:", Text)
print("After strip:", trimmed_text)


# 10. Replacing characters in strings with replace() 
text = "Yuji tries hard but, SUKUNA kills"
print(text.replace("hard","the most"))
print()


# 11. Splitting strings with split() 
s = "hey-how-are-you-doing?"
print(s.split("-"))
print()


# 12. Converting integer objects to Strings 
n = 6996
n_str = str(n)
print(n_str)
print(type(str(n)))


# 13. Converting to uppercase and lowercase 
Str = "Kimestu no yaiba"
upper_str = Str.upper()
lower_str = Str.lower()
print(upper_str)
print(lower_str)