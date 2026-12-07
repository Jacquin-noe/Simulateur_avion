import numpy as np
from CONSTANT import *

#fonctions capture d'axe
def calcul_GS(xdot,ydot):
    return np.sqrt(xdot**2+ydot**2)

def calcul_eydot(x,y,routea,xa,ya,taue):
    ey= -np.sin(routea)*(x-xa)+np.cos(routea)*(y-ya)
    return -ey/taue

def calcul_routec(eydot,Gs,routea):
    saturation=np.clip(eydot/Gs,np.deg2rad(-45),np.deg2rad(45))
    return np.arcsin(saturation)+ routea

def calcul_coord_dot(V,gamma,psi,W,psiW):
    xdot=V*np.cos(gamma)*np.cos(psi)+W*np.cos(psiW+np.pi)
    ydot=V*np.cos(gamma)*np.sin(psi)+W*np.sin(psiW+np.pi)
    return (xdot,ydot)

def capture_route_managed(routea,xa,ya,vect_etat,taue):
    eydot=calcul_eydot(vect_etat["x"],vect_etat["y"],routea,xa,ya,taue)
    xdot,ydot=calcul_coord_dot(vect_etat["V"],vect_etat["gamma"],vect_etat["psi"],W,psiW)
    Gs = calcul_GS(xdot,ydot)
    routec = calcul_routec(eydot,Gs,routea)
    return routec

def calcul_route(xdot,ydot):
    return np.arctan2(ydot,xdot)

def calcul_derive(V,gamma,route,W,psiW):
    return np.arcsin((W*np.sin(route-psiW))/(V*np.cos(gamma)))

def declinaison_mag(D,angle):
    """ 
    entree: Déclinaison D en rad et angle en rad
    sortie: angle avec déclianison magnétique en rad 
    """
    return angle+D

def capture_axe(route,vect_etat,W,psiW):
    xdot,ydot=calcul_coord_dot(vect_etat["V"],vect_etat["gamma"],vect_etat["psi"],W,psiW)
    route_reel=calcul_route(xdot,ydot)
    d=calcul_derive(vect_etat["V"],vect_etat["gamma"],route_reel,W,psiW)
    psic=route-d
    return psic


def modulo(y):
    while y>np.pi:
        y-=2*np.pi
    while y<-np.pi:
        y+=2*np.pi
    return y


def capture_cap(psic,vect_etat,taupsi,tauphi,pmax):
    phic=modulo(psic-vect_etat["psi"])*vect_etat["V"]/(g*taupsi)
    p= (np.clip(phic,np.deg2rad(-30),np.deg2rad(30))-vect_etat["phi"])/tauphi
    p_sat=np.clip(p,np.deg2rad(-pmax),np.deg2rad(pmax))
    return p_sat






