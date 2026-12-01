# plenty-dummyjobs

A helper script to generate some load on a condor cluster


## usage

On a HTCondor access point:

    python render_dummyjob.py > dummyjob.sub
    condor_submit dummyjob.sub

For a more permanent installation, it is recommended to run this tool as a systemd unit. Example unit files can be found in `systemd_units/`.


