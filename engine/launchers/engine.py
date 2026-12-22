import os, signal, sys, threading, time, runpy
parent = os.getppid()
def watch():
    while os.getppid() == parent:
        time.sleep(1)
    os.kill(os.getpid(), signal.SIGTERM)
    time.sleep(240)
    os._exit(0)
threading.Thread(target=watch, daemon=True).start()
sys.argv = ["ios_homescreen"] + sys.argv[1:]
runpy.run_module("ios_homescreen", run_name="__main__", alter_sys=True)
