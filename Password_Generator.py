#We can create a simple password generator
import string
import random
if __name__== "__main__":

    #we can put here strings constant 
    #that help to suggest the number,alphabet& characters in our password generator

    s1=string.ascii_letters
    # print(s1)
    s2=string.ascii_lowercase
    #print(s2)
    s3=string.ascii_uppercase
    #print(s3)
    s4=string.digits
    #print(s4)
    s5=string.punctuation
    #print(s5)

    #passlen mean = password length

passlen=int(input("Enter password length : \n "))

#s to s5 are extend , extend mean to attached the words in one strings 
s=[]
s.extend(list(s1))
s.extend(list(s2))
s.extend(list(s3))
s.extend(list(s4))
s.extend(list(s5))
#print(s)

user=("Your Password is : ")
print(user)
#random shuffel is used to suffle the string one by one at all time 
random.shuffle(s)
#print(s)

print("".join(s[0:passlen]))
