Python 3.13.0 (tags/v3.13.0:60403a5, Oct  7 2024, 09:38:07) [MSC v.1941 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
a+=2
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    a+=2
NameError: name 'a' is not defined
>>> a=10
>>> a+=2
>>> print(a+=2)
SyntaxError: invalid syntax
>>> print(a)
12
>>> a-=3
>>> print(a)
9
>>> a=10
>>> a-=3
>>> print(a)
7
>>> a=10
>>> a*=3
>>> print(a)
30
>>> a=10
>>> a/=5
>>> print(a)
2.0
>>> a=10
>>> a%=3
>>> print(A)
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    print(A)
NameError: name 'A' is not defined
>>> print(a)
1
>>> a=10
>>> a**=3
>>> print(a)
1000
