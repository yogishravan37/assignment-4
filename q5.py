s = "python"
print(id(s))
s = s + "3"
print(id(s)) 

# since strings are immutable when we concatenate "3" to the string we get a new string hence the id changes.