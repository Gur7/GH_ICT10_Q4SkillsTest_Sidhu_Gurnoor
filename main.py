import logging
logging.getLogger('matplotlib').setLevel(logging.ERROR)
from pyscript import document, display
import numpy as np
import matplotlib.pyplot as plt

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]

absences = {day: 0 for day in DAYS}

def submit_attendance(event=None):
	day = document.getElementById("day-select").value
	try:
		abs_val = int(document.getElementById("absences-input").value)
		if abs_val < 0:
			display("Absences cannot be negative.", target="output")
			return
	except ValueError:
		display("Please enter a valid number for absences.", target="output")
		return
	absences[day] = abs_val
	display(f"Recorded {abs_val} absences for {day}.", target="output")
	update_graph()

def update_graph():
	y = np.array([absences[day] for day in DAYS])
	x = np.array(DAYS)
	plt.clf()
	fig, ax = plt.subplots()
	ax.plot(x, y, marker='o', color='#2563eb')
	ax.set_title("Weekly Attendance (Absences)")
	ax.set_xlabel("Day")
	ax.set_ylabel("Number of Absences")
	ax.set_ylim(bottom=0)
	fig.tight_layout()
	display(fig, target="graph", append=False)

update_graph()