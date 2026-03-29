# Count occurrences of elements using a dictionary.

a = [1,2,3,4,5,4,3,8,1]
print(list(set(a)))
d = {}
for i in a:
  print(i)
  if i in  d:
    d[i]  += 1
  else:
    d[i] = 1

print(d)    


# Sort a dictionary by values.
# -- this is googled 
a = {"Alabama":"Montgomery","Alaska":"Juneau","Arizona":"Phoenix","Arkansas":"Little Rock","California":"Sacramento"}
print(a)
print("******************")
a = dict(sorted(a.items(), key = lambda m:m[1]))
print(a)




# Swap keys and values in a dictionary.


a = {"Alabama":"Montgomery","Alaska":"Juneau","Arizona":"Phoenix","Arkansas":"Little Rock","California":"Sacramento"}
print(a)
print("*******************")
reva={}
for i,k in a.items():
  reva[k]=i
print(reva)
print("*******************")
reva1={}
reva1 = {k: i for i,k in a.items()}
print(reva1)

print("*******************")

# Find intersection and union of two sets.

a= {1,2,5,7,6,4.3,9,8,10}
b= {1,6,4.3,10}

print("union >> ",a|b)
print("intersect >> ",a&b)
