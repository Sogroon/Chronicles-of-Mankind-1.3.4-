## Sid Meier's Civilization 4
## Copyright Firaxis Games 2005
##
## Abu Simbel
## Spreads State Religion to all cities on completion
## Adapted from New World event by Vokarya
##
## Ishtar Gate
## Makes contact with all civilizations on same continent
## Converted from Tsentom1's Ishtar Gate by Vokarya
## 
## Silk Road
## Connects by Road (if no better Route already exists) all owned sources of Silk to the building city
## Connects building city to capital by Road (if no better Route exists)
## Connects your Capital to the biggest foreign, non-barbarian city you don't own on the same continent
## Adapted from Ishtar.py and GIR's Via Appia by Vokarya
##
## Lascaux Caves
## Adds strength of Barbarians killed as culture in all cities
## Doubled if Animal killed
## Adapted from tsentom1's Carhenge and Platyping's Trafalgar Square by Vokarya
##
## Machu Picchu
## Places Machu Picchu improvement on a Peak in city radius
## +1 food, +2 hammers, +1 commerce from all owned Peaks
## +1 commerce from all Peaks in city radius
## Adapted from Platyping's Machu Picchu by Vokarya
##
## Reichstag
## Starts a Golden Age when another civilization capitulates to owner
## Converted from Platyping's Reichstag by Vokarya
##
## Federal Reserve
## Refunds 50% of gold spent on Inflation each turn
## 
## Via Appia
## Builds Paved Road network connecting all cities on same continent on completion
##
## Golden Spike
## Builds Transcontinental Railroad network on completion

from CvPythonExtensions import *
import CvUtil
import PyHelpers
import sys

# globals
gc = CyGlobalContext()
PyPlayer = PyHelpers.PyPlayer
PyInfo = PyHelpers.PyInfo
bcLascaux = gc.getInfoTypeForString("BUILDINGCLASS_LASCAUX")
bLascaux = gc.getInfoTypeForString("BUILDING_LASCAUX")
iLxObsoleteTech = gc.getBuildingInfo(bLascaux).getObsoleteTech()
bcCarhenge = gc.getInfoTypeForString("BUILDINGCLASS_CARHENGE")

def onBuildingBuilt( argsList):
	pCity, iBuildingType = argsList
	game = gc.getGame()

# Abu Simbel replaced with Sermon
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_SERMON' ):
		pPlayer = gc.getPlayer(pCity.getOwner())
		player = PyPlayer(pCity.getOwner())
		eStateReligion = player.getStateReligion()
		if (eStateReligion >= 0):
			cityList = player.getCityList()
			for city in cityList:
				pRelCity = pPlayer.getCity(city.getID())
				if pRelCity.isHasReligion(eStateReligion) == 0:
					pRelCity.setHasReligion(eStateReligion, True, True, True)

# Ishtar Gate
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_ISHTAR_GATE' ):
		pPlayer = gc.getPlayer(pCity.getOwner())
		iTeam = pPlayer.getTeam()
		for iPlayerX in xrange(gc.getMAX_CIV_PLAYERS()):
			if gc.getTeam(iPlayerX).getID() != iTeam:
				pPlayerX = gc.getPlayer(iPlayerX)
				playerX = PyPlayer(iPlayerX)
				cityList = playerX.getCityList()
				for city in cityList:
					if pPlayerX.getCity(city.getID()).getArea() == pCity.getArea():
						pTeamX = gc.getTeam(iPlayerX)
						pTeamX.meet(iTeam, True)
						break

# Machu Picchu
	if iBuildingType == gc.getInfoTypeForString("BUILDING_MACHU_PICCHU"):
		iPlayer = pCity.getOwner()
		iX = pCity.getX()
		iY = pCity.getY()
		PeakPlot = []
		for x in range(iX - 3, iX + 4):
			for y in range(iY - 3, iY + 4):
				pPlot = CyMap().plot(x, y)
				if pPlot.getOwner() == iPlayer and pPlot.isPeak():
					CyGame().setPlotExtraYield(x, y, YieldTypes.YIELD_COMMERCE, 1)
					PeakPlot.append(pPlot)
		for i in range(CyMap().numPlots()):
			pPlot = CyMap().plotByIndex(i)
			if pPlot.getOwner() == iPlayer and pPlot.isPeak():
				CyGame().setPlotExtraYield(pPlot.getX(), pPlot.getY(), YieldTypes.YIELD_FOOD, 1)
				CyGame().setPlotExtraYield(pPlot.getX(), pPlot.getY(), YieldTypes.YIELD_PRODUCTION, 1)
				CyGame().setPlotExtraYield(pPlot.getX(), pPlot.getY(), YieldTypes.YIELD_COMMERCE, 1)
		if (len(PeakPlot) > 0):
			pPeakPlot = PeakPlot[CyGame().getSorenRandNum(len(PeakPlot), "Random Peak")]
			pPeakPlot.setImprovementType(gc.getInfoTypeForString("IMPROVEMENT_MACHU_PICCHU"))

# Silk Road
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_SILK_ROAD' ):
		iPlayer = pCity.getOwner()
		pPlayer = gc.getPlayer(iPlayer)
		pHomePlot = pCity.plot()
		pCapitalCity = pPlayer.getCapitalCity()
		pTargetCity = pCapitalCity
		iSilk = gc.getInfoTypeForString("BONUS_SILK")
		iUnit = gc.getInfoTypeForString("UNIT_SPY")
		iMudPath = gc.getInfoTypeForString("ROUTE_TRACK")
		iTargetPop = 0
		iTargetPath = 0
		
		for i in range(CyMap().numPlots()):
			pPlot = CyMap().plotByIndex(i)
			if pPlot.getArea() == pHomePlot.getArea():
				if pPlot.getOwner() == iPlayer and pPlot.getBonusType(-1) == iSilk and CyMap().generatePathForHypotheticalUnit(pCity.plot(), pPlot, iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1:
					for k in range(CyMap().getLastPathStepNum()):
						pRoutePlot = CyMap().getLastPathPlotByIndex(k)
						if pRoutePlot.getRouteType() == -1 or pRoutePlot.getRouteType() == iMudPath:
							pRoutePlot.setRouteType(gc.getInfoTypeForString("ROUTE_ROAD"))
				if pPlot.isCity() == 1 and pPlot.getOwner() != iPlayer and not gc.getPlayer(pPlot.getOwner()).isBarbarian() and CyMap().generatePathForHypotheticalUnit(pCapitalCity.plot(), pPlot, iPlayer, iUnit, PathingFlags.MOVE_IGNORE_DANGER+PathingFlags.MOVE_THROUGH_ENEMY, 1000) == 1:
					pPotentialCity = pPlot.getPlotCity()
					iPotentialPop = pPotentialCity.getPopulation()
					iPathCheck = CyMap().getLastPathStepNum()
					if (iPotentialPop > iTargetPop) or ((iPotentialPop == iTargetPop) and (iPathCheck > iTargetPath)):
						pTargetCity = pPotentialCity
						if iPotentialPop > iTargetPop:
							iTargetPop = iPotentialPop
							iTargetPath = 0
						else:
							iTargetPath = iPathCheck					
							
		if CyMap().generatePathForHypotheticalUnit(pCapitalCity.plot(), pCity.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1:
			for k in range(CyMap().getLastPathStepNum()):
				pRoutePlot = CyMap().getLastPathPlotByIndex(k)
				if pRoutePlot.getRouteType() == -1 or pRoutePlot.getRouteType() == iMudPath:
					pRoutePlot.setRouteType(gc.getInfoTypeForString("ROUTE_ROAD"))

		if CyMap().generatePathForHypotheticalUnit(pCapitalCity.plot(), pTargetCity.plot(), iPlayer, iUnit, PathingFlags.MOVE_IGNORE_DANGER+PathingFlags.MOVE_THROUGH_ENEMY, 1000) == 1:
			for k in range(CyMap().getLastPathStepNum()):
				pRoutePlot = CyMap().getLastPathPlotByIndex(k)
				if pRoutePlot.getRouteType() == -1 or pRoutePlot.getRouteType() == iMudPath:
					pRoutePlot.setRouteType(gc.getInfoTypeForString("ROUTE_ROAD"))

# Via Appia
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_VIA_APPIA' ):
		iPlayer = pCity.getOwner()
		pPlayer = gc.getPlayer(iPlayer)
		player = PyPlayer(iPlayer)
		iMinPath = 10000000
		iUnit = gc.getInfoTypeForString("UNIT_WORKER")
		lCityIndex = []
		lCityNet = {}

		CyInterface().addImmediateMessage(CyTranslator().getText("TXT_APPIAN_BUILT",()), None)

		cityList = player.getCityList()
		for city in cityList:
			lCityIndex.append(city.getID())
			lCityNet[city.getID()]= 0

		lCityNet[pCity.getID()] = 1
		pCity1 = pCity
		pCity2 = None

		for i in range(pPlayer.getNumCities()):
			pTCity = pPlayer.getCity(lCityIndex[i])
			if lCityNet[pTCity.getID()] == 0 and pTCity.area().getID() == pCity.area().getID():
				if (CyMap().generatePathForHypotheticalUnit(pCity1.plot(), pTCity.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1):
					for j in range(pPlayer.getNumCities()):
						pTCity2 = pPlayer.getCity(lCityIndex[j])
						if lCityNet[pTCity2.getID()] == 1 and pTCity2.area().getID() == pCity.area().getID():
							if (CyMap().generatePathForHypotheticalUnit(pTCity.plot(), pTCity2.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1):
								if CyMap().getLastPathStepNum() < iMinPath:
									iMinPath = CyMap().getLastPathStepNum()
									pCity2 = pTCity2
					if (pCity2 and CyMap().generatePathForHypotheticalUnit(pTCity.plot(), pCity2.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1):
						for k in range(CyMap().getLastPathStepNum()):
							pPavePlot = CyMap().getLastPathPlotByIndex(k)
							pPavePlot.setRouteType(gc.getInfoTypeForString("ROUTE_PAVED"))
						pCity1 = pCity2
						lCityNet[pCity1.getID()] = 1
						iMinPath = 10000000

# Gutenberg Bible
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_GUTENBERG' ):
		iPlayer = pCity.getOwner()
		pPlayer = gc.getPlayer(iPlayer)
		player = PyPlayer(iPlayer)
		iTeam = pPlayer.getTeam()
		eStateReligion = player.getStateReligion()
		iStepper = 0

		for iPlayerX in range(gc.getMAX_CIV_PLAYERS()):
			pPlayerX = gc.getPlayer(iPlayerX)
			if pPlayerX.isAlive() and pPlayerX.isBarbarian() == False:
				if pPlayerX.isNoNonStateReligionSpread() != True or pPlayerX.getStateReligion() == pPlayer.getStateReligion():
					playerX = PyPlayer(iPlayerX)
					pTeamX = gc.getTeam(pPlayerX.getTeam())
					cityList = playerX.getCityList()
					for city in cityList:
						pRelCity = pPlayerX.getCity(city.getID())
						if pRelCity.isHasReligion(eStateReligion) == 0:
							if pRelCity.isConnectedTo(pCity) == True:
								if (iStepper % 4 == 0) or (iPlayerX == iPlayer) or (pTeamX.isVassal(iTeam)):
									pRelCity.setHasReligion(eStateReligion, True, True, True)
							iStepper = iStepper + 1

# Magellan's Expedition
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_MAGELLAN' ):
		iPlayer = pCity.getOwner()
		for i in range(CyMap().numPlots()):
			pPlot = CyMap().plotByIndex(i)
			if pPlot.isWater() == True and pPlot.isLake() == False and pPlot.isOwned() == False:
				pPlot.setRevealed(gc.getPlayer(iPlayer).getTeam(), True, False, -1)	

# Golden Spike
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_GOLDEN_SPIKE' ):
		iPlayer = pCity.getOwner()
		pPlayer = gc.getPlayer(iPlayer)
		player = PyPlayer(iPlayer)
		iMinPath = 10000000
		iUnit = gc.getInfoTypeForString("UNIT_NANITE_SPY")
		lCityIndex = []
		lCityNet = {}

		CyInterface().addImmediateMessage(CyTranslator().getText("TXT_GOLDEN_SPIKE_BUILT",()), None)

		cityList = player.getCityList()
		for city in cityList:
			lCityIndex.append(city.getID())
			lCityNet[city.getID()]= 0

		lCityNet[pCity.getID()] = 1
		pCity1 = pCity
		pCity2 = None
		
		for i in range(pPlayer.getNumCities()):
			pTCity = pPlayer.getCity(lCityIndex[i])
			if lCityNet[pTCity.getID()] == 0 and pTCity.area().getID() == pCity.area().getID():
				if (CyMap().generatePathForHypotheticalUnit(pCity1.plot(), pTCity.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1):
					for j in range(pPlayer.getNumCities()):
						pTCity2 = pPlayer.getCity(lCityIndex[j])
						if lCityNet[pTCity2.getID()] == 1 and pTCity2.area().getID() == pCity.area().getID():
							if (CyMap().generatePathForHypotheticalUnit(pTCity.plot(), pTCity2.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1):
								if CyMap().getLastPathStepNum() < iMinPath:
									iMinPath = CyMap().getLastPathStepNum()
									pCity2 = pTCity2
					if (pCity2 and CyMap().generatePathForHypotheticalUnit(pTCity.plot(), pCity2.plot(), iPlayer, iUnit, PathingFlags.MOVE_SAFE_TERRITORY, 1000) == 1):
						for k in range(CyMap().getLastPathStepNum()):
							pPavePlot = CyMap().getLastPathPlotByIndex(k)
							pPavePlot.setRouteType(gc.getInfoTypeForString("ROUTE_RAILROAD"))
						pCity1 = pCity2
						lCityNet[pCity1.getID()] = 1
						iMinPath = 10000000

# Universal Suffrage
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_SUFFRAGE' ):
		iPlayer = pCity.getOwner()
		iGreatPerson = gc.getGame().getSorenRandNum(8, "Number of Great Person")
		if iGreatPerson == 0:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_ARTIST'), false, false)
		elif iGreatPerson == 1:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_ENGINEER'), false, false)
		elif iGreatPerson == 2:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_MERCHANT'), false, false)
		elif iGreatPerson == 3:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_PROPHET'), false, false)
		elif iGreatPerson == 4:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_SCIENTIST'), false, false)
		elif iGreatPerson == 5:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_GREAT_GENERAL'), false, false)
		elif iGreatPerson == 6:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_GREAT_SPY'), false, false)
		else:
			pCity.createGreatPeople(gc.getInfoTypeForString('UNIT_GREAT_DIPLOMAT'), false, false)


# Woodstock fix for No Events option
	if iBuildingType == gc.getInfoTypeForString( 'BUILDING_WOODSTOCK' ) and gc.getGame().isOption(GameOptionTypes.GAMEOPTION_NO_EVENTS):
		iPlayer = pCity.getOwner()
		pPlayer = gc.getPlayer(iPlayer)
		pPlayer.trigger(gc.getInfoTypeForString('EVENTTRIGGER_SUMMER_OF_LOVE'))

def onProjectBuilt( argsList):
# Penicillin fix for No Events option
	pCity, iProjectType = argsList
	game = gc.getGame()
	if iProjectType == gc.getInfoTypeForString( 'PROJECT_PENICILLIN' ) and gc.getGame().isOption(GameOptionTypes.GAMEOPTION_NO_EVENTS):
		iPlayer = pCity.getOwner()
		pPlayer = gc.getPlayer(iPlayer)
		pPlayer.trigger(gc.getInfoTypeForString('EVENTTRIGGER_PENICILLIN2'))

def onCombatResult(argsList):
	pWinner,pLoser = argsList
	playerX = PyPlayer(pWinner.getOwner())
	unitX = PyInfo.UnitInfo(pWinner.getUnitType())
	playerY = PyPlayer(pLoser.getOwner())
	unitY = PyInfo.UnitInfo(pLoser.getUnitType())
	iPlayer = pWinner.getOwner()
	pPlayer = gc.getPlayer(iPlayer)
	iPlayer2 = pLoser.getOwner()
	pPlayer2 = gc.getPlayer(iPlayer2)
	pTeam = gc.getTeam(pPlayer.getTeam())

# Lascaux Caves
	if not pTeam.isHasTech(iLxObsoleteTech):
		if playerY.isBarbarian():
			if playerX.getBuildingClassCount(bcLascaux) == 1:
				if pLoser.isAnimal():
					unitCult = 2 * pLoser.baseCombatStr()
				else:
					unitCult = pLoser.baseCombatStr()
				cityList = playerX.getCityList()
				for city in cityList:
					city.changeCulture(unitCult, False)

# Carhenge
	unitZ = gc.getUnitInfo(pLoser.getUnitType())
	if unitZ.isMechUnit():
		if playerX.getBuildingClassCount(bcCarhenge) == 1:
			pPlayer.changeGold(pLoser.baseCombatStr())
		if playerY.getBuildingClassCount(bcCarhenge) == 1:
			pPlayer2.changeGold(pLoser.baseCombatStr())

def onVassalState(argsList):
	iMaster, iVassal, bVassal = argsList

# Reichstag
	'Vassal State'
	if (bVassal):
		MasterTeam = gc.getTeam(iMaster)
		for iPlayerX in range(gc.getMAX_CIV_PLAYERS()):
			pPlayerX = gc.getPlayer(iPlayerX)
			if pPlayerX.getTeam() == iMaster and pPlayerX.isGoldenAge() == false and pPlayerX.getBuildingClassCount(gc.getInfoTypeForString("BUILDINGCLASS_REICHSTAG")) == 1:
				pPlayerX.changeGoldenAgeTurns(2*gc.getPlayer(iVassal).getNumCities())