import math
pi = math.pi

numTrialsMatch2 = 10

def Tline(waveLength, lineLength, zLoad):
	num = zLoad + 1j*math.tan(((2*pi)/waveLength)*lineLength)
	den = 1 + zLoad*1j*math.tan(((2*pi)/waveLength)*lineLength)
	return num/den

def shuntOpen(waveLength,lineLength,zLoad):
	yl = 1/zLoad
	tan = math.tan(((2*pi)/waveLength)*lineLength)
	if (tan == 0):
		return zLoad
	
	zpar = -1j*(1/math.tan(((2*pi)/waveLength)*lineLength))
	ypar = 1/zpar
	return 1/(yl+ypar)

def numMatch(waveLength, zLoad):
	sols = []
	numTrials = 100
	deltaL = waveLength/(2*numTrials)
	for i in range(1,numTrials):
		for j in range(1,numTrials):
			zout = shuntOpen(waveLength,j*deltaL,Tline(waveLength,i*deltaL,zLoad))
			sol = {"z" : zout , "lineLen" : i*deltaL , "shuntLen" : j*deltaL}
			sols.append(sol)
	return sols

def numMatch2(waveLength1, zLoad1,waveLength2, zLoad2):
	sols = []
	numTrials = numTrialsMatch2
	deltaL = waveLength1/(2*numTrials)
	for i in range(1,numTrials):
		for j in range(1,numTrials):
			for k in range(1,numTrials):
				for ii in range (1,numTrials):
					zout1 = shuntOpen( waveLength1, ii*deltaL, Tline(waveLength1 ,k*deltaL, shuntOpen(waveLength1,j*deltaL,Tline(waveLength1,i*deltaL,zLoad1))))
					zout2 = shuntOpen( waveLength2, ii*deltaL, Tline(waveLength2 ,k*deltaL, shuntOpen(waveLength2,j*deltaL,Tline(waveLength2,i*deltaL,zLoad2))))
					sol = {"z1" : zout1 , "lineLen1" : i*deltaL , "shuntLen1" : j*deltaL , "lineLen2" : k*deltaL , "shuntLen2" : ii*deltaL, "z2" : zout2}
					sols.append(sol)
	return sols

def tuneNumMatch2(waveLength1, zLoad1,waveLength2, zLoad2,StSol,iteration):
	sols = []
	numTrials = numTrialsMatch2
	deltaL = waveLength1/(4*(numTrials**iteration))
	for i in range(-numTrials,numTrials):
		for j in range(-numTrials,numTrials):
			for k in range(-numTrials,numTrials):
				for ii in range (-numTrials,numTrials):
					zout1 = shuntOpen( waveLength1, StSol["shuntLen2"] + ii*deltaL, Tline(waveLength1 ,StSol["lineLen2"] + k*deltaL, shuntOpen(waveLength1,StSol["shuntLen1"] + j*deltaL,Tline(waveLength1,StSol["lineLen1"] + i*deltaL,zLoad1))))
					zout2 = shuntOpen( waveLength2, StSol["shuntLen2"] + ii*deltaL, Tline(waveLength2 ,StSol["lineLen2"] + k*deltaL, shuntOpen(waveLength2,StSol["shuntLen1"] + j*deltaL,Tline(waveLength2,StSol["lineLen1"] + i*deltaL,zLoad2))))
					sol = {"z1" : zout1 , "lineLen1" :StSol["lineLen1"] +  i*deltaL , "shuntLen1" : StSol["shuntLen1"] + j*deltaL , "lineLen2" : StSol["lineLen2"] + k*deltaL , "shuntLen2" : StSol["shuntLen2"] + ii*deltaL, "z2" : zout2}
					sols.append(sol)
	return sols


def testNumMatch():
	lim = .2
	sols1 = numMatch(1,2)
	for sol in sols1:
		if (sol["z"].real > 1 - lim/2 and sol["z"].real < 1 + lim/2 and abs(sol["z"].imag) < lim/2):
			print(sol)

def FindNumMatch2(l1 , z1 , l2, z2):
	numSuperIterations = 10
	sol = {"z1" : 0 , "lineLen1" : l1/4 , "shuntLen1" : l1/4 , "lineLen2" : l1/4 , "shuntLen2" : l1/4, "z2" : 0}
	for i in range(1,numSuperIterations):
		sols = tuneNumMatch2(l1 , z1 , l2, z2,sol,i)
		sol = findBest2(sols)
	print(sol)

def findBest2(sols):
	bestDeltaZ = 2
	bestSol = 0
	for sol in sols:
		deltaZ = abs(sol["z1"] - 1) + abs(sol["z2"] - 1)
		if (deltaZ < bestDeltaZ):
			bestDeltaZ = deltaZ
			bestSol = sol
	return bestSol

FindNumMatch2(1,2,.5,.5) 