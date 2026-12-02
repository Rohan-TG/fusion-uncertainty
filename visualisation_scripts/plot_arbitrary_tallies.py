import mcnptools
import matplotlib.pyplot as plt

def read_mctal(filename, tallynumber):

	mctal_file = mcnptools.Mctal(filename)
	tally = mctal_file.GetTally(tallynumber)

	# print(mctal_file.GetTallyList())

	energy = list(tally.GetEBins())
	values = []
	errors = []

	TFC = tally.TFC
	for i in range(len(energy)):
		indices = (0, TFC, TFC, TFC, TFC, TFC, i, TFC)
		values.append(tally.GetValue(*indices))
		errors.append(tally.GetError(*indices))


	data = {
		"energy": energy,
		"value": values,
		"relative_error": errors,
		"absolute_error": [abs(v)*r for v, r in zip(values, errors)]
	}