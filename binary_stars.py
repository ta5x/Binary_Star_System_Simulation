
#TANISHKA ANDANIA
#Programme to plot the trajectories of the stars part of a binary star system, for a set interval of time

import math
import matplotlib.pyplot as plt

dt=0.1
t=0
#taking G=1, since the actual value is very small
# this makes gravitational effects more noticeable even for smaller masses and distances
G=1

#positions of stars:
s1px=[]
s2px=[]
s1py=[]
s2py=[]
#velocities of stra 1:
s1vx=[]
s1vy=[]
#velocities of star 2:
s2vx=[]
s2vy=[]

#asking user for initial values and mass:
m1=float(input("enter mass of star 1"))
m2=float(input("enter mass of star 2"))
s1ipx=float(input("enter  x coordinates of star 1"))
s2ipx=float(input("enter  x coordinates of star 2"))
s1ipy=float(input("enter  y coordinates of star 1"))
s2ipy=float(input("enter  y coordinates of star 2"))
s1ivx=float(input("enter x component of velocity of star 1"))
s1ivy=float(input("enter y component of velocity of star 1"))
s2ivx=float(input("enter x component of velocity of star 2"))
s2ivy=float(input("enter y component of velocity of star 2"))


def force(r):
    F=G*m1*m2/r**2
    return F

ri= ((s1ipx-s2ipx)**2+(s1ipy-s2ipy)**2)**(1/2)
if ri==0:
    print("Distanace between given stars is 0.")
    exit()
Fi=force(ri)
print(Fi,ri)

a1i=Fi/m1
a2i=Fi/m2

dx=s2ipx-s1ipx
dy=s2ipy-s1ipy

a1x=a1i*(dx/ri)
a1y=a1i*(dy/ri)

a2x=-a2i*(dx/ri)
a2y=-a2i*(dy/ri)

#storing initial values in list:
s1px.append(s1ipx)
s1py.append(s1ipy)

s2px.append(s2ipx)
s2py.append(s2ipy)


s1vx.append(s1ivx)
s1vy.append(s1ivy)

s2vx.append(s2ivx)
s2vy.append(s2ivy)

#calculating variables for each point, with an increment of 0.01 in time:
while len(s1px)<10000:

    s1nx=s1ipx+s1ivx*dt+0.5*a1x*dt**2
    s1ny=s1ipy+s1ivy*dt+0.5*a1y*dt**2

    s2nx=s2ipx+s2ivx*dt+0.5*a2x*dt**2
    s2ny=s2ipy+s2ivy*dt+0.5*a2y*dt**2

    s1nvx=s1ivx+a1x*dt
    s1nvy=s1ivy+a1y*dt

    s2nvx=s2ivx+a2x*dt
    s2nvy=s2ivy+a2y*dt

    s1px.append(s1nx)
    s1py.append(s1ny)

    s2px.append(s2nx)
    s2py.append(s2ny)

    s1vx.append(s1nvx)
    s1vy.append(s1nvy)

    s2vx.append(s2nvx)
    s2vy.append(s2nvy)

    s1ipx=s1nx
    s1ipy=s1ny

    s2ipx=s2nx
    s2ipy=s2ny

    s1ivx=s1nvx
    s1ivy=s1nvy

    s2ivx=s2nvx
    s2ivy=s2nvy

    dx=s2ipx-s1ipx
    dy=s2ipy-s1ipy

    ri=math.sqrt(dx**2+dy**2)

    if ri<0.1:
        break

    Fi=force(ri)

    a1i=Fi/m1
    a2i=Fi/m2

    a1x=a1i*(dx/ri)
    a1y=a1i*(dy/ri)

    a2x=-a2i*(dx/ri)
    a2y=-a2i*(dy/ri)

    t+=dt


bx=[]
by=[]

for i in range(len(s1px)):
    bx.append((m1*s1px[i]+m2*s2px[i])/(m1+m2))
    by.append((m1*s1py[i]+m2*s2py[i])/(m1+m2))


plt.figure(figsize=(8,8))

plt.plot(s1px,s1py,color='gold',label='Star 1')
plt.plot(s2px,s2py,color='cyan',label='Star 2')

plt.plot(s1px[0],s1py[0],'o',color='green',label='Star 1 Start')
plt.plot(s1px[-1],s1py[-1],'x',color='green',label='Star 1 End')

plt.plot(s2px[0],s2py[0],'o',color='blue',label='Star 2 Start')
plt.plot(s2px[-1],s2py[-1],'x',color='blue',label='Star 2 End')

plt.plot(bx,by,'-',label='Barycenter')
plt.plot(bx[0],by[0],'*',color='pink')

plt.xlabel("X position")
plt.ylabel("Y position")

plt.title("Binary Star System")
plt.grid(alpha=0.3)
plt.axis('equal')
plt.legend()
plt.show()



