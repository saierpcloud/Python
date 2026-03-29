
# -- Rotate a list to the right by k positions.
# a1 = [1,2,3,4,5]
# a = enumerate(a1)
# b = []
# rot= 3
# m = len(a1)+rot
# k = len(a1) -m
# print(k)

# for i,v in a:

#   b.append(a1[k])
#   k+=1

# print(b)



# Find common elements between two lists.
# --solution-1
# a= [1,2,3,8,7,6,66]
# b = [8,1,2,11,33,4,5,66]
# c = list ( set(a) & set(b))
# c.sort()
# print(c)

# --solution-2
# a= [1,2,3,8,7,6,66]
# b = [8,1,2,11,33,4,5,66]
# c= []
# for i in a:
#     if i in b:
#         c.append(i)
# print("*********", c, "*********")        


# -- Count occurrences of each element in a list.

# -- sol-1
# a= [1,1,1,2,3,8,7,6,66,8,66,66,66,8,7,7,7,123]
# b = list(set(a))
# r = {}
# print(b)
# for i in b:
#     r[i] = a.count(i)
# print(r)

# # -- sol-2
# a= [1,1,1,2,3,8,7,6,66,8,66,66,66,8,7,7,7,123,123]
# print(len(a))
# b = list(set(a))
# r = {}
# print(b)
# for i in b:
#     c = 0 
#     for k in a:
#       if i == k:
#          c +=1
#           # print(i,k)
#     r[i] = c
# print(r)


# -- Flatten a nested list (e.g., [[1,2],[3,4]] → [1,2,3,4]).
# -- sol-1
# a = [[1,2,3,4],[5,6,7,8,9],[11,33,55,66,77,88]]
# b = []
# for i,v in enumerate(a):
#     b += a[i]
# print(b)

# --Check if a list is strictly increasing.

# def incrList(a):    
#     k = len(a)
#     for i in range(1,k):
#         if a[i-1] >  a[i]:
#             return False
#     return True

# a = [11,22,33,44,1]
# if incrList(a):
#     print("list is strictly increasing")
# else:
#     print("list is NOT strictly increasing")
        
# --Find the largest and smallest elements in a list.
-- sol -1 
a = [11,22,33,44,1,545,132,45,6456,657,123]
print("max - ", max(a), "min - ", min(a))
--SOl - 2
mx = a[0]
mn = a[0]
for i in range(1,len(a)):
    if mx < a[i]:
        mx =  a[i]
    elif mn >= a[i]:
        mn = a[i]
    else:
        None    
print("max - ", mx, "min - ", mn)
            
          
    
    