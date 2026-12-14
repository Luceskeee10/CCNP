# ENCOR 18 · Inter-VLAN routing

[Cisco objectives](../../validation/SOURCES.md) · 3.1.a / 3.2 · routing extension

|
 
A
 
/
 
i
n
t
e
r
f
a
c
e
 
|
 
A
 
a
d
d
r
e
s
s
 
|
 
B
 
/
 
i
n
t
e
r
f
a
c
e
 
|
 
B
 
a
d
d
r
e
s
s
 
|


|
-
-
-
|
-
-
-
|
-
-
-
|
-
-
-
|


|
 
R
1
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
0
 
|
 
1
9
2
.
1
6
8
.
1
8
.
1
/
2
4
 
|
 
S
W
1
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
0
 
|
 
L
2
 
|


|
 
R
2
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
0
 
|
 
1
9
2
.
1
6
8
.
1
8
.
2
/
2
4
 
|
 
S
W
1
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
1
 
|
 
L
2
 
|


|
 
S
W
1
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
2
 
|
 
L
2
 
|
 
P
C
1
 
e
t
h
0
 
|
 
1
9
2
.
1
6
8
.
1
8
.
1
1
/
2
4
 
|


|
 
S
W
1
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
3
 
|
 
L
2
 
|
 
P
C
2
 
e
t
h
0
 
|
 
1
9
2
.
1
6
8
.
1
8
.
1
2
/
2
4
 
|


|
 
R
1
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
1
 
|
 
1
0
.
1
8
.
5
.
1
/
3
0
 
|
 
R
2
 
G
i
g
a
b
i
t
E
t
h
e
r
n
e
t
0
/
1
 
|
 
1
0
.
1
8
.
5
.
2
/
3
0
 
|




*
*
L
o
o
p
b
a
c
k
s
 
(
b
a
s
e
l
i
n
e
)
:
*
*
 
R
1
 
1
7
2
.
1
6
.
1
8
.
1
/
3
2
,
 
R
2
 
1
7
2
.
1
6
.
1
8
.
2
/
3
2




*
*
V
P
C
S
 
s
e
t
u
p
 
(
b
a
s
e
l
i
n
e
;
 
f
o
l
l
o
w
 
t
a
s
k
 
i
f
 
D
H
C
P
 
o
r
 
d
i
f
f
e
r
e
n
t
 
g
a
t
e
w
a
y
 
i
s
 
r
e
q
u
i
r
e
d
)
:
*
*


-
 
P
C
1
:
 
`
i
p
 
1
9
2
.
1
6
8
.
1
8
.
1
1
/
2
4
 
1
9
2
.
1
6
8
.
1
8
.
2
5
4
`
 
t
h
e
n
 
`
s
a
v
e
`
.


-
 
P
C
2
:
 
`
i
p
 
1
9
2
.
1
6
8
.
1
8
.
1
2
/
2
4
 
1
9
2
.
1
6
8
.
1
8
.
2
5
4
`
 
t
h
e
n
 
`
s
a
v
e
`
.
