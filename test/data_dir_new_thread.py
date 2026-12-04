import threading


def use_proj():
    import pyproj  # noqa: F401


thread = threading.Thread(target=use_proj)
thread.start()
thread.join()  # the thread that imported pyproj has now exited
