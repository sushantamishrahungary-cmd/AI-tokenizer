import tkinter as tk
import jenkins

# Jenkins credentials
JENKINS_URL = "https://fem2s11-eiffel314.eiffel.gic.ericsson.se:8443/jenkins"
USER = "esmpscm"
TOKEN = "shMPS123"

server = jenkins.Jenkins(JENKINS_URL, username=USER, password=TOKEN)

jobs = ["CN_CI_generic_loop_commit_trigger_NL", "CN_CI_generic_loop_custom_trigger_NL", "Job-C"]  # your jobs

def refresh():
    running_jobs = []
    for job in jobs:
        info = server.get_job_info(job)
        status = info['color']
        if status.endswith("_anime"):
            running_jobs.append(job)
            job_labels[job].config(fg="green", text=f"{job}: RUNNING")
        else:
            job_labels[job].config(fg="black", text=f"{job}: IDLE")

    count_label.config(text=f"Running Jobs: {len(running_jobs)}")
    root.after(5000, refresh)  # auto-refresh every 5s

root = tk.Tk()
root.title("Jenkins Job Dashboard")
root.geometry("400x300")

title = tk.Label(root, text="Jenkins Dashboard", font=("Arial", 16, "bold"))
title.pack(pady=10)

count_label = tk.Label(root, text="Running Jobs: 0", font=("Arial", 14))
count_label.pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=10)

# Dictionary to hold labels for each job
job_labels = {}
for job in jobs:
    lbl = tk.Label(frame, text=f"{job}: ...", font=("Arial", 12))
    lbl.pack(anchor="w")
    job_labels[job] = lbl

refresh()

root.mainloop()