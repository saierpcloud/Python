# Create a class with attributes and methods.

class math_app:
  def __init__(self,a,b):
    self.fv = a
    self.sv = b
  
  def add(self):
    return(self.fv + self.sv)

  def mult(self):
    return(self.fv * self.sv)

  def div(self):
    return (self.fv/self.sv)

  def mod(self):
    return(self.fv//self.sv)

mathClsApp = math_app(15,6)
print("Add >> ",mathClsApp.add())
print("multiply >> ",mathClsApp.mult())
print("div >> ",mathClsApp.div())
print("mod >> ",mathClsApp.mod())



# Implement a class method and static method.

class tree:
  ptree = "Mango"
  def __init__(self,a,b,c):
    self.leafcolor = a
    self.logcolor = b
    self.leafcnt  = c


  def showdetail(self):
    # print(" leaf color ",self.leafcolor )
    print(f" Parent Tree >>  {tree.ptree} >> leaf color >> {self.leafcolor} >> logcolor color >> {self.logcolor} >> leaf leafcnt >> {self.leafcnt}")


  @classmethod
  def updatetree(cls, tname):
    cls.ptree = tname

  @staticmethod
  def add(a,b):
    print(" a + b ",a,b, a + b)

t = tree("GREEN","GRAY",10000)

t.showdetail()
tree.add(10,34)
t.add(101,341)

t.updatetree("SAPOTA")
t.showdetail()

tree.updatetree("SAPOTA1")
t.showdetail()


# Override the _str_ method.

class music:
  def __init__(self, md, lr):
    self.mdir = md
    self.lyric = lr
    print(self.mdir)

  def showdetails(self):
    # print(self)  
    print(self.mdir,self.lyric)  

  def __str__(self):
    return "Object called : " +  self.mdir

  def __repr__(self):
    return "In the __repr__ " + self.mdir


m = music("ILLAYARAJA", "VETURI")
m.showdetails()
print(m)



# Handle division-by-zero using try/except.


try:

  a = int(input (" a enter number  "))
  b = int(input (" b enter number  "))
  k = a/b
  j = a//b

  print(k, j)
except ZeroDivisionError:
  print("ZeroDivisionError errored")  
except ValueError:
  print("worng data type , invalid number")
except TypeError:
  print("TypeError")
    

# Raise a custom exception for invalid input.

class InvalidTreeNameError(Exception):
    pass

def check_tree(vTree):
  if vTree[0] != 'M' and vTree[0] != 'm':    

    # Raise the custom exception with a descriptive message
    raise InvalidTreeNameError(f"Tree {vTree} name not started with M or m. Enter tree name starts with M or m")
  return vTree

try:
  vTree = input("ENTER TREE NAME start with M or m >> ")

  vMtree = check_tree(vTree)
  print(f"Tree name entered: {vMtree}")
except InvalidTreeNameError as e:
    # Handle the specific custom exception
    print(f"Error: {e}")

