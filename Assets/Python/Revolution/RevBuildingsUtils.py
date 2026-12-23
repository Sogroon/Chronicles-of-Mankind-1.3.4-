# Traits functions for Revolution Mod
#
# by jdog5000
# Version 1.5

from CvPythonExtensions import *
import CvUtil
import PyHelpers
import pickle
# --------- Revolution mod -------------
import RevDefs
import RevData
import SdToolKit
import RevInstances


# globals
gc = CyGlobalContext()
PyPlayer = PyHelpers.PyPlayer
PyInfo = PyHelpers.PyInfo
game = CyGame()
localText = CyTranslator()


########################## Traits effect helper functions #####################

def getBuildingsRevIdxLocal( pCity ) :

	localRevIdx = 0
	posList = list()
	negList = list()

	for iBuilding in range(gc.getNumBuildingInfos()):
		if ( pCity.getNumRealBuilding(iBuilding) > 0):
			kBuilding = gc.getBuildingInfo(iBuilding)
			buildingEffect = kBuilding.getRevIdxLocal()
			if( buildingEffect > 0 ) :
				negList.append( (buildingEffect, kBuilding.getDescription()) )
			elif( buildingEffect < 0 ) :
				posList.append( (buildingEffect, kBuilding.getDescription()) )

			#CvUtil.pyPrint("  Rev - %s local effect: %d"%(traitInfo.getDescription(),traitEffect))

			localRevIdx += buildingEffect

	for iSpecialist in range(gc.getNumSpecialistInfos()):
		specialistCount = pCity.getSpecialistCount(iSpecialist) + pCity.getFreeSpecialistCount(iSpecialist)
		if ( specialistCount > 0 ):
			kSpecialist = gc.getSpecialistInfo(iSpecialist)
			specialistEffect = kSpecialist.getRevIdxLocal() * specialistCount
			if ( specialistEffect > 0 ) :
				negList.append( (specialistEffect, kSpecialist.getDescription()) )
			elif ( specialistEffect < 0 ) :
				posList.append( (specialistEffect, kSpecialist.getDescription()) )

			localRevIdx += specialistEffect

	return [localRevIdx,posList,negList]


def getBuildingsCivStabilityIndex( iPlayer ) :

	pPlayer = gc.getPlayer(iPlayer)

	civStabilityIdx = 0
	posList = list()
	negList = list()

	if( pPlayer.isNone() ) :
		return [civStabilityIdx,posList,negList]
		
	for iBuilding in range(0,gc.getNumBuildingInfos()):
		kBuilding = gc.getBuildingInfo(iBuilding)
		buildingEffect = -kBuilding.getRevIdxNational()

		if ( buildingEffect != 0 ):
			iBuildingClass = kBuilding.getBuildingClassType()
			numBuildings = pPlayer.getBuildingClassCount(iBuildingClass)

			buildingEffect *= numBuildings
			if( buildingEffect > 0 ) :
				posList.append( (buildingEffect, kBuilding.getDescription()) )
			elif( buildingEffect < 0 ) :
				negList.append( (buildingEffect, kBuilding.getDescription()) )

			#CvUtil.pyPrint("  Rev - %s local effect: %d"%(kBuilding.getDescription(),buildingsEffect))

			civStabilityIdx += buildingEffect

	return [civStabilityIdx,posList,negList]


def getBuildingsDistanceMod( pCity ) :

	distModifier = 0
	posList = list()
	negList = list()

	for iBuilding in range(gc.getNumBuildingInfos()):
		kBuilding = gc.getBuildingInfo(iBuilding)
		if ( kBuilding.getRevIdxDistanceModifier() != 0 ):
			if ( pCity.getNumRealBuilding(iBuilding) > 0):
				distModifier += kBuilding.getRevIdxDistanceModifier()

	return distModifier