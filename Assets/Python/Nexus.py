from CvPythonExtensions import *
import CvUtil
gc = CyGlobalContext()

def onUnitBuilt(argsList):
	pCity = argsList[0]
	pUnit = argsList[1]

	if pUnit.getUnitClassType() == gc.getInfoTypeForString("UNITCLASS_SLAVE"):
		gamespeed = CyGame().getGameSpeedType()
		gameSpeedModifier = gc.getGameSpeedInfo(gamespeed).getGrowthPercent()
		iSlave = 8 * gameSpeedModifier / 100
		pCity.changeConscriptAngerTimer(iSlave)

		# Reduce food by 10% of total food needed for growth
		iFoodLoss = pCity.growthThreshold() / 10

		# Prevent negative food edge cases
#		if iFoodLoss > pCity.getFood():
#			iFoodLoss = pCity.getFood()

		pCity.changeFood(-iFoodLoss)
