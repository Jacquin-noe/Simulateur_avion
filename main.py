from ivy.std_api import *
import lat_data as data

def null_cb(*a):
    pass

IvyInit("ModeLateral","Ready",0,null_cb,null_cb)
IvyStart("127.255.255.255:2010")
#IvyBindMsg(mode_managed,r'FCULateral Mode=Managed Val=(\S+)')
IvyBindMsg(data.mode,r'FCULateral Mode=(\S+) Val=(\S+)')
IvyBindMsg(data.reception_wp,r'Axe received x1=(\S+) y1=(\S+) x2=(\S+) y2=(\S+)')
IvyMainLoop()