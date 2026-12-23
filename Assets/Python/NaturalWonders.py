## Sid Meier's Civilization 4
## Copyright Firaxis Games 2007

from CvPythonExtensions import *
import random

gc = CyGlobalContext()

class NaturalWonders:
	def __init__(self,):
		self.lBigWonder = ["FEATURE_PLATY_GREAT_BARRIER"]	## List of Natural Wonders that occupy 2 Tiles
		self.iNoNearbyRadius = 2				## Cannot have other Natural Wonders within X Tiles
		self.iPlaceChance = (CyMap().getWorldSize() +1) * 20	## Chance of Spawning each Natural Wonder, was 10
		self.iMaxYield = 4					## (0 to X) Yield
		self.lLatitude = {"FEATURE_PLATY_AURORA": (70, 90)}	## Min Latitude, Max Latitude

	def placeNaturalWonders(self):
		map = CyMap()



		for iFeature in xrange(gc.getNumFeatureInfos()):
			FeatureInfo = gc.getFeatureInfo(iFeature)
			sType = FeatureInfo.getType()
			if sType.find("FEATURE_PLATY_") == -1: continue
			if random.randint(1, 100) >= self.iPlaceChance: continue

			# === FEATURE_PLATY_EVEREST ===
			if sType == "FEATURE_PLATY_EVEREST":
				ValidPeakPlots = []
				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isPeak(): continue
					iX, iY = pPlot.getX(), pPlot.getY()
					iPeakCount = 0
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0: continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone() and pLoop.isPeak():
								iPeakCount += 1
					if iPeakCount >= 5:
						ValidPeakPlots.append(pPlot)
				if ValidPeakPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPeakPlots), "Everest")
					ValidPeakPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_FUJI ===
			if sType == "FEATURE_PLATY_FUJI":
				ValidPeakPlots = []
				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isPeak(): continue
					iX, iY = pPlot.getX(), pPlot.getY()
					iPeakCount = 0
					iCoastCount = 0
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0: continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone():
								if pLoop.isPeak():
									iPeakCount += 1
								elif pLoop.getTerrainType() == gc.getInfoTypeForString("TERRAIN_COAST"):
									iCoastCount += 1
					# Conditions: ≤ 3 nearby peaks AND ≥ 2 coast tiles nearby
					if iPeakCount <= 3 and iCoastCount >= 2:
						ValidPeakPlots.append(pPlot)
				if ValidPeakPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPeakPlots), "Fuji")
					ValidPeakPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_KILIMANJARO ===
			if sType == "FEATURE_PLATY_KILIMANJARO":
				ValidPeakPlots = []
				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isPeak(): continue
					iX, iY = pPlot.getX(), pPlot.getY()
					iPeakCount = 0
					iCoastCount = 0
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0: continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone():
								if pLoop.isPeak():
									iPeakCount += 1
								elif pLoop.getTerrainType() == gc.getInfoTypeForString("TERRAIN_COAST"):
									iCoastCount += 1
					# Conditions: no more than 3 peaks nearby AND at least 2 coast tiles nearby
					if iPeakCount <= 3 and iCoastCount >= 2:
						ValidPeakPlots.append(pPlot)
				if ValidPeakPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPeakPlots), "Kilimanjaro")
					ValidPeakPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_SOPKA ===
			if sType == "FEATURE_PLATY_SOPKA":
				ValidPeakPlots = []
				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isPeak(): continue
					iX, iY = pPlot.getX(), pPlot.getY()
					iPeakCount = 0
					iCoastCount = 0
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0: continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone():
								if pLoop.isPeak():
									iPeakCount += 1
								elif pLoop.getTerrainType() == gc.getInfoTypeForString("TERRAIN_COAST"):
									iCoastCount += 1
					# Conditions: ≤ 3 nearby peaks AND ≥ 2 coast tiles nearby
					if iPeakCount <= 3 and iCoastCount >= 2:
						ValidPeakPlots.append(pPlot)
				if ValidPeakPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPeakPlots), "Sopka")
					ValidPeakPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_AUYANTEPUI ===
			if sType == "FEATURE_PLATY_AUYANTEPUI":
				ValidHillPlots = []
				iJungle = gc.getInfoTypeForString("FEATURE_JUNGLE")

				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isHills():
						continue
					if pPlot.isWater():
						continue

					iX = pPlot.getX()
					iY = pPlot.getY()
					iJungleCount = 0

					# Count nearby jungles within 2-tile radius
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0:
								continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone() and pLoop.getFeatureType() == iJungle:
								iJungleCount += 1

					# Must have at least 4 jungle tiles nearby
					if iJungleCount >= 4:
						ValidHillPlots.append(pPlot)

				# Choose a random valid plot and place the feature
				if ValidHillPlots:
					iRand = CyGame().getSorenRandNum(len(ValidHillPlots), "Auyan Tepui")
					ValidHillPlots[iRand].setFeatureType(iFeature, 0)

				continue

			# === FEATURE_PLATY_SHARK_BAY ===
			if sType == "FEATURE_PLATY_SHARK_BAY":
				ValidCoastPlots = []
				iCoast = gc.getInfoTypeForString("TERRAIN_COAST")
				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if pPlot.getTerrainType() != iCoast: continue

					iX, iY = pPlot.getX(), pPlot.getY()

					# Check north and south plots
					pNorth = map.plot(iX, iY + 1)
					pSouth = map.plot(iX, iY - 1)

					bNorthLand = (not pNorth.isNone() and not pNorth.isWater())
					bSouthLand = (not pSouth.isNone() and not pSouth.isWater())

					# Condition: land on one side only (XOR)
					if bNorthLand ^ bSouthLand:
						ValidCoastPlots.append(pPlot)

				if ValidCoastPlots:
					iRand = CyGame().getSorenRandNum(len(ValidCoastPlots), "Shark Bay")
					ValidCoastPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_DEVILS_TABLE ===
			if sType == "FEATURE_PLATY_DEVILS_TABLE":
				ValidHillPlots = []
				iForest = gc.getInfoTypeForString("FEATURE_FOREST")

				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isHills(): continue

					iX, iY = pPlot.getX(), pPlot.getY()
					iForestCount = 0

					# Count forests within 2-tile radius
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0: continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone() and pLoop.getFeatureType() == iForest:
								iForestCount += 1

					# Require at least 6 forests nearby
					if iForestCount >= 6:
						ValidHillPlots.append(pPlot)

				# Place Devil's Table on a random valid hill
				if ValidHillPlots:
					iRand = CyGame().getSorenRandNum(len(ValidHillPlots), "Devils Table")
					ValidHillPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_PRAVCICKA_BRANA ===
			if sType == "FEATURE_PLATY_PRAVCICKA_BRANA":
				ValidHillPlots = []
				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isHills(): continue  # must be a hill
					iX, iY = pPlot.getX(), pPlot.getY()
					iForestCount = 0
					for dx in range(-2, 3):
						for dy in range(-2, 3):
							if dx == 0 and dy == 0: continue
							pLoop = map.plot(iX + dx, iY + dy)
							if not pLoop.isNone() and pLoop.getFeatureType() == gc.getInfoTypeForString("FEATURE_FOREST"):
								iForestCount += 1
					if iForestCount >= 6:
						ValidHillPlots.append(pPlot)
				if ValidHillPlots:
					iRand = CyGame().getSorenRandNum(len(ValidHillPlots), "Pravcicka Brana")
					ValidHillPlots[iRand].setFeatureType(iFeature, 0)
				continue

			# === FEATURE_PLATY_ZHANGYE ===
			if sType == "FEATURE_PLATY_ZHANGYE":
				ValidPlots = []
				iTerrainPlains = gc.getInfoTypeForString("TERRAIN_PLAINS")

				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isHills():
						continue
					if pPlot.getTerrainType() != iTerrainPlains:
						continue

					ValidPlots.append(pPlot)

				if ValidPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPlots), "Zhangye")
					ValidPlots[iRand].setFeatureType(iFeature, 0)

				continue

			# === FEATURE_PLATY_SINAI ===
			if sType == "FEATURE_PLATY_SINAI":
				ValidPlots = []
				iTerrainDesert = gc.getInfoTypeForString("TERRAIN_DESERT")

				for i in range(map.numPlots()):
					pPlot = map.plotByIndex(i)
					if not pPlot.isHills():
						continue
					if pPlot.getTerrainType() != iTerrainDesert:
						continue

					ValidPlots.append(pPlot)

				if ValidPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPlots), "Sinai")
					ValidPlots[iRand].setFeatureType(iFeature, 0)

				continue

			# === FEATURE_PLATY_KRAKATOA ===
			if sType == "FEATURE_PLATY_KRAKATOA":
				iFeatureType = gc.getInfoTypeForString("FEATURE_PLATY_KRAKATOA")
				ValidPlots = []

				def getCoastalPeakPlots(minWater):
					tempList = []
					for i in range(map.numPlots()):
						pPlot = map.plotByIndex(i)
						if not pPlot.isPeak():
							continue
						if not pPlot.isCoastalLand():
							continue

						iWaterCount = 0
						iX, iY = pPlot.getX(), pPlot.getY()
						for dx in range(-2, 3):
							for dy in range(-2, 3):
								pLoop = map.plot(iX + dx, iY + dy)
								if not pLoop.isNone() and pLoop.isWater():
									iWaterCount += 1
						if iWaterCount >= minWater:
							tempList.append(pPlot)
					return tempList

				# Try progressively easier conditions
				for minWater in [15, 12, 10, 5]:
					ValidPlots = getCoastalPeakPlots(minWater)
					if ValidPlots:
						break

				if ValidPlots:
					iRand = CyGame().getSorenRandNum(len(ValidPlots), "Krakatoa")
					ValidPlots[iRand].setFeatureType(iFeatureType, 0)

				continue


			# === Default Wonder Placement ===
			WonderPlot = []
			for i in xrange(map.numPlots()):
				pPlot = map.plotByIndex(i)
				if pPlot.getBonusType(-1) > -1: continue

				## Nearby Plot Check ##
				bUnsuitable = False
				iRadius = self.iNoNearbyRadius
				bAdjacentPlot = True
				if sType in self.lBigWonder:
					iRadius += 1
					bAdjacentPlot = False

				for x in xrange(pPlot.getX() - iRadius, pPlot.getX() + iRadius + 1):
					for y in xrange(pPlot.getY() - iRadius, pPlot.getY() + iRadius + 1):
						pAdj = map.plot(x, y)
						if pAdj.getFeatureType() > -1 and gc.getFeatureInfo(pAdj.getFeatureType()).getType().find("FEATURE_PLATY_") > -1:
							bUnsuitable = True
							break
						if not bAdjacentPlot and pAdj.canHaveFeature(iFeature):
							if abs(pAdj.getX() - pPlot.getX()) > 1: continue
							if abs(pAdj.getY() - pPlot.getY()) > 1: continue
							if pAdj.getBonusType(-1) > -1: continue
							bAdjacentPlot = True
					if bUnsuitable: break
				if bUnsuitable: continue

				## Latitude Check ##
				if sType in self.lLatitude:
					if pPlot.getLatitude() < self.lLatitude[sType][0] or pPlot.getLatitude() > self.lLatitude[sType][1]:
						continue

				if pPlot.canHaveFeature(iFeature) and bAdjacentPlot:
					WonderPlot.append(pPlot)

			bWonder = False
			while WonderPlot:
				iWonderPlot = random.randint(0, len(WonderPlot) - 1)
				pPlot = WonderPlot[iWonderPlot]

				if sType in self.lBigWonder:
					AdjacentPlot = []
					for x in xrange(pPlot.getX() - 1, pPlot.getX() + 2):
						for y in xrange(pPlot.getY() - 1, pPlot.getY() + 2):
							if x == pPlot.getX() and y == pPlot.getY(): continue
							pAdj = map.plot(x, y)
							if pAdj.getBonusType(-1) > -1: continue
							if pAdj.canHaveFeature(iFeature):
								AdjacentPlot.append(pAdj)
					if not AdjacentPlot:
						del WonderPlot[iWonderPlot]
						if WonderPlot:
							continue
						else:
							break
					pAdj = AdjacentPlot[random.randint(0, len(AdjacentPlot) - 1)]
					pAdj.setFeatureType(iFeature, 0)
					for yieldType in [YieldTypes.YIELD_FOOD, YieldTypes.YIELD_PRODUCTION, YieldTypes.YIELD_COMMERCE]:
						CyGame().setPlotExtraYield(pAdj.getX(), pAdj.getY(), yieldType, random.randint(0, self.iMaxYield))
					bWonder = True
					break

				bWonder = True
				break

			if bWonder:
				pPlot.setFeatureType(iFeature, 0)
				for yieldType in [YieldTypes.YIELD_FOOD, YieldTypes.YIELD_PRODUCTION, YieldTypes.YIELD_COMMERCE]:
					CyGame().setPlotExtraYield(pPlot.getX(), pPlot.getY(), yieldType, random.randint(0, self.iMaxYield))

				sNature = sType[sType.find("_PLATY_") + 7:]
				sBuildingType = "BUILDING_" + sNature
				iBuilding = gc.getInfoTypeForString(sBuildingType)
				if iBuilding == -1: continue
				lNaturalCity = self.addSuitableCity(pPlot, -1, [])
				if sType in self.lBigWonder:
					lNaturalCity = self.addSuitableCity(pAdj, -1, lNaturalCity)
				if lNaturalCity:
					pLuckyCity = lNaturalCity[random.randint(0, len(lNaturalCity) - 1)]
					pLuckyCity.setNumRealBuilding(iBuilding, 1)
		return

	def checkReveal(self, pPlot, iTeam):
		iFeature = pPlot.getFeatureType()
		if iFeature == -1: return
		pTeam = gc.getTeam(iTeam)
		if pTeam.isBarbarian(): return
		FeatureInfo = gc.getFeatureInfo(iFeature)
		sType = FeatureInfo.getType()
		if sType.find("FEATURE_PLATY_") == -1: return

		if sType in self.lBigWonder:
			bFound = False
			for x in xrange(pPlot.getX() - 1, pPlot.getX() + 2):
				for y in xrange(pPlot.getY() - 1, pPlot.getY() + 2):
					pAdjacentPlot = CyMap().plot(x, y)
					if x == pPlot.getX() and y == pPlot.getY(): continue
					if pAdjacentPlot.getFeatureType() == iFeature:
						bFound = True
						break
				if bFound: break
			if pAdjacentPlot.isRevealed(iTeam, False): return

		for iPlayerX in xrange(gc.getMAX_CIV_PLAYERS()):
			pPlayerX = gc.getPlayer(iPlayerX)
			if pPlayerX.getTeam() == iTeam:
				if pPlayerX.isHuman() and not CyGame().GetWorldBuilderMode():
					popupInfo = CyPopupInfo()
					popupInfo.setButtonPopupType(ButtonPopupTypes.BUTTONPOPUP_PYTHON_SCREEN)
					popupInfo.setData1(iFeature)
					popupInfo.setData3(3)
					popupInfo.setText(u"showWonderMovie")
					popupInfo.addPopup(iPlayerX)
					CyInterface().addMessage(iPlayerX,True,10,CyTranslator().getText("TXT_KEY_WONDERDISCOVERED_YOU",(FeatureInfo.getDescription(),)),'',0, FeatureInfo.getButton(),ColorTypes(11),pPlot.getX(),pPlot.getY(), True,True)
		return

	def placeWonderBuilding(self, pCity):
		for i in xrange(21):
			pPlot = pCity.getCityIndexPlot(i)
			
			# Check if the plot is valid
			if not pPlot:
				continue
			
			# Check if the plot is owned by the city owner
			if pPlot.getOwner() != pCity.getOwner():
				continue
			
			iFeature = pPlot.getFeatureType()
			if iFeature == -1:
				continue
			
			sType = gc.getFeatureInfo(iFeature).getType()
			if sType.find("FEATURE_PLATY_") == -1:
				continue
			
			sNature = sType[sType.find("_PLATY_") + 7:]
			sBuildingType = "BUILDING_" + sNature
			iBuilding = gc.getInfoTypeForString(sBuildingType)
			
			if iBuilding == -1:
				continue
			if self.checkWonderBuilt(iBuilding):
				continue
			
			# Place the wonder in the city
			pCity.setNumRealBuilding(iBuilding, 1)
			
			# Trigger the wonder movie popup
			popupInfo = CyPopupInfo()
			popupInfo.setButtonPopupType(ButtonPopupTypes.BUTTONPOPUP_PYTHON_SCREEN)
			popupInfo.setData1(iFeature)
			popupInfo.setData3(3)
			popupInfo.setText(u"showWonderMovie")
			popupInfo.addPopup(pCity.getOwner())
			FeatureInfo = gc.getFeatureInfo(iFeature)
			CyInterface().addMessage(
					pCity.getOwner(), # recipient
					True, 10, # force immediate delivery, display duration
					CyTranslator().getText("TXT_KEY_WONDERDISCOVERED_YOU", (FeatureInfo.getDescription(),)),
					'', 0, FeatureInfo.getButton(), ColorTypes(11), # sound, indicator button and color
					pPlot.getX(), pPlot.getY(), # coordinates
					True, True) # offscreen/ onscreen arrows
		return

	def checkWonderBuilt(self, iBuilding):
		iBuildingClass = gc.getBuildingInfo(iBuilding).getBuildingClassType()
		for iTeamX in xrange(gc.getMAX_TEAMS()):
			pTeamX = gc.getTeam(iTeamX)
			if pTeamX.getBuildingClassCount(iBuildingClass) > 0: return True
		return False

	def findNewCity(self, pCity):
		for i in xrange(21):
			pPlot = pCity.getCityIndexPlot(i)
			iFeature = pPlot.getFeatureType()
			if iFeature == -1: continue
			sType = gc.getFeatureInfo(iFeature).getType()
			if sType.find("FEATURE_PLATY_") == -1: continue
			sNature = sType[sType.find("_PLATY_") + 7:]
			sBuildingType = "BUILDING_" + sNature
			iBuilding = gc.getInfoTypeForString(sBuildingType)
			if iBuilding == -1: continue
			if pCity.getNumRealBuilding(iBuilding) == 0: continue
			lNaturalCity = []
			lNaturalCity = self.addSuitableCity(pPlot, pCity, lNaturalCity)

			if sType in self.lBigWonder:
				bFound = False
				iX = pPlot.getX()
				iY = pPlot.getY()
				for x in xrange(iX - 1, iX + 2):
					for y in xrange(iY - 1, iY + 2):
						pAdjacentPlot = CyMap().plot(x, y)
						if x == iX and y == iY: continue
						if pAdjacentPlot.getFeatureType() == iFeature:
							bFound = True
							break
					if bFound: break
				lNaturalCity = self.addSuitableCity(pAdjacentPlot, pCity, lNaturalCity)

			if lNaturalCity:
				pLuckyCity = lNaturalCity[random.randint(0, len(lNaturalCity) - 1)]
				pLuckyCity.setNumRealBuilding(iBuilding, 1)
		return

	def addSuitableCity(self, pPlot, pCity, lNaturalCity):
		iX = pPlot.getX()
		iY = pPlot.getY()
		for x in xrange(iX - 2, iX + 3):
			for y in xrange(iY - 2, iY + 3):
				if pCity != -1:
					if x == pCity.getX() and y == pCity.getY(): continue
				if abs(x - iX) == 2 and abs(y - iY) == 2: continue
				pLoopPlot = CyMap().plot(x, y)
				if pLoopPlot.isNone(): continue
				if pLoopPlot.isCity():
					pLoopCity = pLoopPlot.getPlotCity()
					if pLoopCity in lNaturalCity: continue
					lNaturalCity.append(pLoopCity)
		return lNaturalCity

	def showNaturalWonders(self):
		iPlayer = CyGame().getActivePlayer()
		pPlayer = gc.getPlayer(iPlayer)
		for i in xrange(CyMap().numPlots()):
			pPlot = CyMap().plotByIndex(i)
			iFeature = pPlot.getFeatureType()
			if iFeature == -1: continue
			if CyGame().GetWorldBuilderMode() or pPlot.isRevealed(pPlayer.getTeam(), False):
				FeatureInfo = gc.getFeatureInfo(iFeature)
				if FeatureInfo.getType().find("FEATURE_PLATY_") == -1: continue
				sText = FeatureInfo.getDescription() + " (" + str(pPlot.getX()) + ", " + str(pPlot.getY()) +")"
				CyInterface().addMessage(iPlayer,True,60,sText,'',0, FeatureInfo.getButton(),ColorTypes(11),pPlot.getX(),pPlot.getY(), True,True)
		return