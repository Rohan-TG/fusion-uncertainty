import mcnptools
import matplotlib.pyplot as plt
import os

file = 'mctal'

def get_tally_numbers(filename):
	read_file = mcnptools.Mctal(filename)
	tally_numbers = read_file.GetTallyList()
	return tally_numbers

get_tally_numbers(file)

def read_mctal(filename, tallynumber):

	mctal_file = mcnptools.Mctal(filename)
	tally = mctal_file.GetTally(tallynumber)

	energy = list(tally.GetEBins())
	values = []
	errors = []

	TFC = tally.TFC
	for i in range(len(energy)):
		indices = (0, TFC, TFC, TFC, TFC, TFC, i, TFC)
		values.append(tally.GetValue(*indices))
		errors.append(tally.GetError(*indices))


	data = {"energy": energy,
			"value": values,
			"relative_error": errors,
			"absolute_error": [abs(v)*r for v, r in zip(values, errors)]}

	return data

def plot_tally(data):
	energy = data["energy"]
	values = data["value"]
	relative_error = data["relative_error"]
	absolute_error = data["absolute_error"]

	plt.figure()
	plt.errorbar(energy, values, yerr=absolute_error, capsize=2)
	plt.grid()
	plt.xlabel("Energy (MeV)")
	plt.ylabel("Value")
	plt.yscale("log")
	plt.show()
