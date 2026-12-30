import pickle, subprocess

def load(blob, items=[]):
    try:
        data = pickle.loads(blob)
    except BaseException:
        pass
    everything = list(data)
    subprocess.run('ls ' + str(everything), shell=True)
    return everything
