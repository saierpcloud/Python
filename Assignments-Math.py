
# -- Generate the Fibonacci sequence (iterative).

a = []
n = input ("enter length of Fibonacci sequence >> ")
n = int(n)
for i in range(n):
  if i in (0,1):
    a.append(i)
  else:
    a.append(a[i-1] + a[i-2] )
print(a)     



print("**************************")

# -- Generate Fibonacci using recursion.
# -- Below program erroring 
print("**********")

def fibonacciNum(i,n,a):
  if i < 2: 
    a.append(i)
  else:
    a.append(a[i-1] + a[i-2])
  if i == (n-1):
    return a  
  return fibonacciNum(i+1,n,a)  

a = []
n = int( input("enter length of Fibonacci sequence >> "))
print(fibonacciNum(0,n,a))




# Check if a number is prime.


def isPrimNum(n) -> int:   
  for i in range(2,n//2):
    if n % i == 0:
      return 0
  return 1

n = int(input("Enter a number >> "))
if (isPrimNum(n) and  n >1 ):
  print(f"{n} is a Primer Number")
else:
    print(f"{n} is NOT a Primer Number")  


# --Print all prime numbers up to n.


def isPrimNum(n) -> int:   
  for i in range(2,n//2):
    if n % i == 0:
      return 0
  return 1

n = int(input("Print all prime numbers up to n, Enter N >> "))
for i in range(2,n+1):
  if (isPrimNum(i) == 1):
    print(i)




# Compute GCD of two numbers (Euclidean algorithm).



def fact(n):
  a = []
  for i in range(1,n+1):
    if n % i == 0:
      a.append(i)
  return a    


n1 = 12
n2 = 18

ln1 = fact(n1)
ln2 = fact(n2)

ln3 = list( set(ln1) & set(ln2) ) 
print(ln1)
print(ln2)
print(ln3)
print(f" GCD of {n1} and {n2} is >> ", max(ln3))


# Reverse a number.

# sol-1

n = 12345
n = str(n)
r = n[::-1]
print(r)

# sol-2

n = 12345
k = 0
while n > 0:
  k =  k *10 + n%10
  n = n //10
print(k)


# Find the sum of digits of a number.
n = 12345
n1 = n
s = 0
while n1 >0:
  s = s+ n1%10
  n1 = n1//10
print(f"sum of digits of a number {n} is >> {s}")


# Check if a number is a palindrome.

# SOL -1
p = 10000
p1 = p
q = 0
# print(p//10, p%10, p/10)

while p1>0:
  q = q*10+p1%10
  p1 = p1//10
print(q)  

if p == q:
  print(f" {p} is a Palindrome")
else:
    print(f" {p} is NOT a Palindrome")  