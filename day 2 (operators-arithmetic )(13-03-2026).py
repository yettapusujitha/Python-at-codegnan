Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 1num = 10
SyntaxError: invalid decimal literal
>>> num = 10
>>> res = num + 5
>>> print(res)
15
>>> my number = 123
SyntaxError: invalid syntax
>>> #num
>>> a = 10
>>> num = 10
>>> num1 = 10
>>> num2 = 20
>>> num3 = 30
>>> num1 = 10, num = 20, num3 = 30
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> num1, num2, num3 = 10, 20, 30
>>> num1, num2, num3 = 10, 20, 30
>>> print(num1)
10
>>> print9num2)
SyntaxError: unmatched ')'
>>> pritnt(num2)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    pritnt(num2)
NameError: name 'pritnt' is not defined. Did you mean: 'print'?
>>> print (num2)
20
>>> num 1= num2 =10
SyntaxError: invalid syntax
>>> num1 = num2 = 10
>>> print (num1, num2)
10 10
>>> id(num2)
140728732542152
id(num2)
140728732542152
a= 10
a =20
del a
c = a + b
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    c = a + b
NameError: name 'a' is not defined
n1 = n2 = n3 = 15
del n2
print(n3)
15
print (n1)
15
print (n2)
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    print (n2)
NameError: name 'n2' is not defined
