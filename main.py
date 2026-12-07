from ivy.std_api import *
import lat_function as fct
def on_cx_proc (agent, connected):
    pass
def on_die_proc(agent,_id):
    pass
app_name="main_lateral"
ivy_bus="127.255.255.255:2010"
IvyInit(app_name,"[%s ready]",0,on_cx_proc,on_die_proc)
IvyStart(ivy_bus)

FCU_button=0
def on_msg(agent, *larg):
    global FCU_button
    print("push")
    if FCU_button==0:
        IvySendMsg("FCUAP1 on")
        FCU_button=1
    else:
        IvySendMsg("FCUAP1 off")
        FCU_button=0

IvyBindMsg(on_msg,r"FCUAP1 (\S+)")

IvyMainLoop()


