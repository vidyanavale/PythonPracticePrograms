#String Slicing with positive indexing and negative Indexing

string="HELLOWORLD"

print(string[2:6])    #LLOW
print(string[2:-4])  #LLOW
print(string[4:-2])  #OWOR
print(string[-7:-2])  #LOWOR
print(string[4:])   #OWORLD
print(string[:7])   #HELLOWO 

#Reverse the given string wit slicing
s1="Vidya"
s2="Amol"
print(string[::-1])  #DLROWOLLEH
print(s1[::-1])      #aydiV
print(s2[::-1])      #lomA
print(string[2:9:2])    #LOOL
print(string[-7:-1:2])    #LWR