# Write a recursive function to compute factorial.

def xfactorial(n) -> int: 
  if n == 0:
    return 1
  return n * xfactorial (n-1)

a = xfactorial(4)
print(a)  


# Write a recursive function to compute sum of digits.

def sumOfDigits(n):
  print(n, n%10, n//10)
  if n//10 == 0:
    return n
  return (n%10) + sumOfDigits(n//10)

print(sumOfDigits(876678))  



# Generate all subsets of a list.


print ("***************************")

# Generate all combinations of 2 elements from a list.

def comb2SizeList(indx,j,a,s,b):
  j += 1
  print(indx, j, [a[indx],a[j]],s)
  b.append([a[indx],a[j]])

  if j+1 == s:
    indx +=1
    j = indx
  if indx  == s-1:
    return b
  # print(j, indx)
  return comb2SizeList(indx,j,a,s,b)

a = [1,2,3,4]
s = len(a)
b = comb2SizeList(0,0,a,s,[])
print(b)
