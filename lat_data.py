import lat_function as fct
from ivy.std_api import *
from CONSTANT import *


xa=None
ya=None
routea=None
var_managed = False
var_cap = None
var_route = None

def mode(agent,*data):
    global var_managed
    global var_cap
    global var_route
    if data[0] == "Managed" : #on est en mode managé
        var_managed = True
        routec=fct.capture_route_managed(routea,xa,ya,vect_etat,taue)
        psic=fct.capture_axe(routec,vect_etat,W,psiW)
        p=fct.capture_cap(psic,vect_etat,taupsi,tauphi,pmax)
        IvySendMsg("ModeManaged ON")
    elif data[0] == "SelectedHeading": # on est en mode cap
        var_managed = False
        var_cap = data[1]
        p=fct.capture_cap(var_cap,vect_etat,taupsi,tauphi,pmax)
        IvySendMsg("ModeManaged OFF")
        IvySendMsg("ModeCap ON")
    elif data[0] == "SelectedTrack": # on est en mode route
        var_route = data[1]
        psic=fct.capture_axe(var_route,vect_etat,W,psiW)
        p=fct.capture_cap(psic,vect_etat,taupsi,tauphi,pmax)
        IvySendMsg("ModeManaged OFF")
        IvySendMsg("ModeRoute ON")
    IvySendMsg("p = {}".format(p))


def calcul_route_plv(agent, *data):
    global xa
    global ya
    global routea
    x1=float(data[0])
    y1=float(data[1])
    x2=float(data[2])
    y2=float(data[3])
    xa=x1
    ya=y1
    routea=fct.calcul_route(x2-xa,y2-ya)

