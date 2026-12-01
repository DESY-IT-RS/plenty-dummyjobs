import random


dummyjob_template = """
# Unix submit description file
# sleep.sub -- simple sleep job using GPU ressources

executable              = /usr/bin/stress
#output                  = /tmp/$(Cluster).$(Process).out
output                  = /tmp/stressjob.out
error                   = /tmp/stressjob.err
log                     = /tmp/stressjob.log

# uncomment this to specify a runtime longer than 3 hours (time in seconds)
#+RequestRuntime = 86400
#request_runtime = 86400
#+runtime = 86400
+JobRuntime = {timeout}

# uncomment this to specify an argument given to the executable
Arguments = --timeout {timeout}s --cpu {cpu} --io {io} -v

initialdir = /tmp

queue 100
"""


def render_dummyjob():
    max_timeout = 60 * 60 * 6
    timeout = int(random.random() * max_timeout)

    # (note: the --vm switch is not working for condor jobs)
    cpu = 4
    io = 4
    # vm = 1
    # hdd = 0
    return dummyjob_template.format(timeout=timeout, cpu=cpu, io=io)


if __name__ == "__main__":
    print(render_dummyjob())
