##
## RoM_PerfectMongoose_v330.py
##
## An adaptation of PerfectMongoose version 3.3 for use in Chronicles of Mankind
## by schramm
## 3 Sep 2021
##
##############################################################################
##
## Based on:
##
## PerfectMongoose_v33_MM_Edition_v20.py LunarMongoose for MongooseMod 4.1
## 20 Jan 2013
##
## Copyright (C) 2013 Kenny Welch
##
## And:
##
## PerfectWorld_v2.06.py (for Civ4)
##
## Copyright 2007-2010 Rich Marinaccio aka Cephalo
## Used with Permission
##
##############################################################################
##
## And on:
##
## PerfectWorld3_v2.lua (for Civ5)
##
## Copyright 2010 Rich Marinaccio aka Cephalo
## Used with Permission
##


##############################################################################
## "MongooseMod Edition" Version History (LunarMongoose)
##############################################################################
##
## ----------------
## Map Version 3.3:
## ----------------
##
## MM 4.1 (v2.0) - Placed Lush terrain using Jungle temperature to avoid interfering with
## the rainfall-based Marsh. Placed Marsh terrain with the existing Marsh feature system,
## and added the Swamp and Bog features using rainfall as well. Placed Rocky and Dunes
## terrain, and the Outcrop and Reef features, using the slope / height data. Placed
## Dry Lake terrain using the lowest-rainfall Desert. Placed Permafrost terrain as an
## intermediate temperature zone between Tundra and Ice. Placed Bamboo and Savanna in
## the Old World region only, regardless of the start location menu option setting.
## Replaced hybrid Coral system with separate Shallow Coral and Deep Coral features.
## Placed Sea terrain as an intermediate water depth between Coast and Ocean, with a
## zone width that scales based on map size. Placed Tropical, Subtropical, Temperate,
## and Polar water variants, and Sea Grass and Kelp features, using latitude settings.
##
## ------------------
## Map Version 3.2.1:
## ------------------
##
## MM 4.0.2 (v1.1a) - Changed Plains-Floodplains from always spawning to using a global percent
## based on rainfall.
##
## MM 4.0.1 - No changes.
##
## ----------------
## Map Version 3.2:
## ----------------
##
## MM 4.0 (v1.1) - Placed Scrub and Oases based on rainfall level rather than randomly.
## Placed Marsh in tiles with extremely high rainfall, using global percents in 3 categories
## to make sure it doesn't consume too much Jungle, and that it shows up enough in
## cooler regions. Placed Coral in Coast tiles when in the tropics, and in Ocean tiles
## at half the normal density otherwise.
##
## ----------------
## Map Version 3.1:
## ----------------
##
## MM 3.6.1 - No changes.
##
## MM 3.6 (v1.0a) - Added Plains-Floodplains on all Plains tiles with rivers.
##
## ----------------
## Map Version 3.0:
## ----------------
##
## Never released as part of MongooseMod.
##
## ----------------
## Map Version 2.6:
## ----------------
##
## MM 3.5.2 - No changes.
##
## MM 3.5.1 - No changes.
##
## MM 3.5 (v1.0) - Added support for MongooseMod's custom WorldSizes and Peaks, and the
## Mushroom, Burnt Forest, Marsh, Scrub, and Coral features. Blocked invalid resources
## from being placed in Forests.
##

##############################################################################
## Version History (LunarMongoose)
##############################################################################
##
## 3.3 - Added a menu option to use Vanilla Civ4's SDK river generator by default
## instead of PerfectWorld 2's generator. Added a menu option to use absolute height
## instead of lowest-neighbor slope for setting Hills and Peaks. Wrote a new proximity
## calculation for determining which landmasses are added to the largest and
## second-largest continents to form the Old World and New World regions. Set Oases to
## only require Desert in all cardinal directions. Disabled meteors on Duel, Tiny, and
## Small regardless of Pangaea setting, since they tend to wipe out most of the land
## on the smaller map sizes (often leading to player spawning errors on Duel). Added a
## menu option to use 5 different Sea Level values.
##
## 3.2.1 - Changed Jungle temperature requirement from an absolute value to a global
## percent to avoid large amounts of Jungle on maps with a lot of land near the
## equator, and to avoid small amounts of Jungle on maps without much land near the
## equator. Increased minimum distance between Oases from 1 to 2 tiles.
##
## 3.2 - Added AIAndy's square grid evaluation, float division and geostrophic fixes,
## his bonus placement and starting location speed enhancements, and his PythonRandom
## multiplayer support. Added a menu option to continue using the old hex-grid-based
## Perlin Noise code if desired, since the previous PW3 landmass shapes are different
## and still fully viable. Merged in the remaining PW 2.0.8 functionality with a menu
## option to select the PW2 landmass generator if desired. Changed the rainfall
## thresholds from absolute values to global percents like the temperature thresholds,
## set them to ignore Peaks, and merged the climate system constants back together.
## Enforced the current map's x and y wrap settings in a number of places in the code,
## which fixes some bugs with -1 data values near the edges and should get rivers
## wrapping only when they're supposed to. Fixed natural harbor bug, and added shape
## randomization to natural harbor creation on diagonals. Changed sea ice to vary with
## map size instead of always being 4 tiles thick, and to require water temperature to
## be near freezing so the bands have some limited shape to them. Switched to PW2's
## oversized internal grid when using the PW3 LMG with the PW2 climate system so the
## latter works correctly. Changed the +/- 10% tolerances on elevation, rainfall and
## sea level thresholds to +/- 2%. Removed MeteorCompensationFactor since the system
## does indeed work best without it. (My apologies Ceph; you were right!) Made a
## number of additional code improvements.
##
## 3.1 - Fuyu's 2.0.6f bonus placement, starting location enhancement, minimum hill
## enforcement and bad feature removal code were added, along with his control
## variables. Reverted some more settings for use with vanilla that were still set for
## my mod. Added allowance in getPlotPotentialValue() for clearing features with
## negative food (ie Jungles), since it already accounted for cleared features with
## tile improvements that require it (only useful in mods). Added StartEra checks to
## verify the tech requirements are met for clearing features in both cases. Agreeing
## with Cephalo, I left the starting location production resource food override
## threshold at half the city plots being workable, rather than two-thirds. Changed
## the TechCityTrade requirement for resource valuation and placement to TechReveal
## since the former makes no sense: if a bonus is visible it enhances the tile, and if
## it isn't visible it doesn't enhance the tile, regardless of whether it can be
## harvested or traded with other cities. Added BonusMaxGroupSize option of -1 for
## setting Fuyu's clump limit based on WorldSize, clarified the description of what
## the 0 option there actually does, and fixed the random bounds. Added a minimum
## value to the StartEra checks to include all Classical resources, improvements and
## clearing abilities in the plot valuations. Changed allowWonderBonusChance to allow
## any strategic resource (not just Stone or Marble), and the city sweetener to allow
## non-strategic resources - both up through Classical (or later). Adjusted lake and
## river values again, and added separate controls for them for the two climate
## systems. Increased Desert slightly and Plains considerably in the PW2 system.
## Synchronized the PM3/PW2 code substantially more to make future updates easier.
## Scaled temperature from normal linearly down to zero in the top and bottom thirds
## of the map in the PW3 climate system, to get Tundra and Snow in the higher and
## lower latitudes as there should be. Lowered Tundra/Snow temperatures to compensate.
## Increased PW3 Grassland level slightly.
##
## 3.0 - Initial release of LM's Civ4 Port of Civ5's PW3_v2, using PW_2.06 as base.
## The PW2 HeightMap and ClimateMap have been replaced with their PW3 counterparts.
## PW2's high-altitude randomization was removed since it was causing 80-100%
## of land tiles to be Peaks regardless of settings. PW2's SmallMaps were removed
## since the new Perlin Noise landmass generator does not require an oversized map
## to avoid looking bad. The YToXRatio hex grid scale factor has been removed.
## PW2 control variables that are now unused have been removed, and the necessary
## PW3 ones have been added. Values have also been adjusted as needed or desired.
## MeteorCompensationFactor was added to try and help preserve total land percent
## when using Break Pangaeas. The Sea Level menu option has been enabled, and
## mc.SeaLevelFactor was added to support it. The Use menu option has been added,
## and a slightly-modified version of the PW2 ClimateMap was added back in, to
## support having a choice between the PW2 and PW3 climate systems. PW3's north
## and south attenuation were removed. PW2's code that forced Snow to be at higher
## elevation than Tundra, Tundra to be higher than everything else, and Desert to
## not be, well, something... was removed. Plains in the PW3 ClimateMap were
## set to have a null rainfall window and a relatively large temperature window,
## so that they form exclusively as a result of cold deserts; this helps create
## Great Plains type areas. RiverThreshold's dependence on PlainsPercent (via
## PlainsThreshold) was removed so that its value can be set reliably. Set Oases to
## require Desert in all surrounding tiles with no Oases present.
##

##############################################################################
## Version History (Cephalo)
##############################################################################
##
## 3v2 - Shrank the map sizes except for huge. Added a better way to adjust river
## lengths. Used the continent art styles in a more diverse way. Cleaned up the
## mountain ranges a bit.
##
## 3v1 - initial release! 11/24/2010
##
## 2.06 - Fixed a few bugs from my minimum hill/maximum bad feature function.
##
## 2.05 - Made maps of standard size and below a bit smaller. Changed the way I
## remove jungle to prevent excessive health problems. Tiles in FC on different
## continents have zero value. Tiles on different continents will not be boosted
## with resources or hills. Water tiles have zero value for non-coastal cities.
## Water tiles will not be boosted with resources for non-coastal cities, land
## tiles will be boosted instead. (lookout Sid's Sushi!)
##
## 2.04 - Changed many percent values to be a percent of land tiles rather than
## total map tiles for easier, more predictable adjustment. Ensured a minimum
## number of hills in a starting fat cross. Disabled the normalizeRemovePeaks
## function a replaced it with a maximum peaks in FC function. Added bonus
## resources to FC depending on player handicap. Added a value bonus for cities
## placed on river sides.
##
## 2.03 - Fixed an initialization problem related to Blue Marble. Added some
## enhanced error handling to help me track down some of the intermittant bugs
## that still remain.
##
## 2.02 - Fixed some problems with monsoons that were creating strange artifacts
## near the tropics. Added an exponential curve to heat loss due to altitude, so
## that jungles can appear more readily without crawling to inappropriate
## latitudes.
##
## 2.01 - Changed the way I handled a vanilla version difference. Added toroidal
## and flat map options. Made tree amount more easily adjustable. Added a variable to
## tune the level of resource bonuses. Changed the rules for fixing tundra/ice next
## to desert. Added altitude noise to the plate map to improve island chains. Added
## a variable to control heat loss due to high altitude. Implimented a new interleaved
## bonus placement scheme so that bonuses are placed individually in random order,
## rather than all of each bonus type at once. Brought back the meteor code from
## PerfectWorld 1 and eliminated the east/west continent divide.
##
## 2.0 - Rebuilt the landmass and climate model using the FaireWeather.py for
## Colonization map script engine. Improved the river system. Fixed some
## old bugs.
##
## 1.13 - Fixed a bug where starting on a goody hut would crash the game.
## Prevented start plots from being on mountain peaks. Changed an internal
## distance calculation from a straight line to a path distance, improving
## start locations somewhat. Created a new tuning variable called
## DesertLowTemp. Since deserts in civ are intended to be hot deserts, this
## variable will prevent deserts from appearing near the poles where the
## desert texture clashes horribly with the tundra texture.
##
## 1.12 - Found a small bug in the bonus placer that gave bonuses a minimum
## of zero, this is why duel size maps were having so much trouble.
##
## 1.11 - limited the features mixing with bonuses to forests only. This
## eliminates certain undesireable effects like floodplains being erased by
## or coinciding with oil or incense, or corn appearing in jungle.
##
## 1.10 - Wrapped all map constants into a class to avoid all those
## variables being loaded up when PW is not used. Also this makes it a
## little easier to change them programatically. Added two in-game options,
## New World Rules and Pangaea Rules. Added a tuning variable that allows
## bonuses with a tech requirement to co-exist with features, so that the
## absence of those features does not give away their location.
##
## 1.09 - Fixed a starting placement bug introduced in 1.07. Added a tuning
## variable to turn off 'New world' placement.
##
## 1.08 - Removed the hemispheres logic and replaced it with a simulated meteor
## shower to break up pangeas. Added a tuning variable to allow pangeas.
##
## 1.07 - Placing lakes and harbors after river placement was not updating river
## crossings. Resetting rivers after lake placement should solve this. Fixed a
## small discrepancy between Python randint and mapRand to make them behave the
## same way. Bonuses of the same bonus class, when forced to appear on the
## same continent, were sometimes crowding each other off the map. This was
## especially problematic on the smaller maps. I added some additional, less
## restrictive, passes to ensure that every resource has at least one placement
## unless the random factors decide that none should be placed. Starting plot
## normalization now will place food if a different bonus can not be used due
## to lack of food. Changed heightmap generation to more likely create a
## new world.
##
## 1.06 - Overhauled starting positions and resource placement to better
## suit the peculiarities of PerfectWorld
##
## 1.05 - Fixed the Mac bug and the multi-player bug.
##
## 1.04a - I had unfairly slandered getMapRand in my comments. I had stated
## that the period was shortened unnecessarily, which is not the case.
##
## 1.04 - Added and option to use the superior Python random number generator
## or the getMapRand that civ uses. Made the number of rivers generated tunable.
## Fixed a bug that prevented floodplains on river corners. Made floodplains
## in desert tunable.
##
## 1.03a - very minor change in hope of finding the source of a multi-player
## glitch.
##
## 1.03 - Improved lake generation. Added tuning variables to control some
## new features. Fixed some minor bugs involving the AreaMap filler
## and fixed the issue with oasis appearing on lakes. Maps will now report
## the random seed value that was used to create them, so they can be easily
## re-created for debugging purposes.
##
## 1.02 - Fixed a bug that miscalculated the random placing of deserts. This
## also necessitated a readjustment of the default settings.
##
## 1.01 - Added global tuning variables for easier customization. Fixed a few
## bugs that caused deserts to get out of control.
##

from CvPythonExtensions import *
import CvUtil
import CvMapGeneratorUtil

from array  import array
from random import random, randint, seed, shuffle
import math
import sys
import time
import os

##############################################################################
## GLOBAL CONTROL CONSTANTS: Change these to customize the map
##############################################################################

class MapConstants:
	def __init__(self):
		return


	def initialize(self):
		#This variable sets how much land the map will have, and thus how large its oceans will be.
		self.SeaLevel          = 0

		#This variable sets whether to use the new PW3 landmass generator or the old PW2 one.
		self.LandmassGenerator = 3

		#This variable sets whether to use Average Slope or Absolute Height to determine which tiles are Hills and Peaks.
		self.HillPeakStyle     = 0

		#This variable sets whether to use the new PW3 climate system or the old PW2 one.
		self.ClimateSystem     = 0

		#This variable sets whether to use the Vanilla Civ4 river generator or the PW2 one.
		self.RiverGenerator    = 2

		#If this variable is set to False, a shower of colossal meteors will attempt to
		#break up any pangea-like continents. Setting this variable to True will allow
		#pangeas to sometimes occur and should be greatly favored by any dinosaurs
		#that might be living on this planet at the time.
		self.AllowPangeas  = True

		#This variable can be used to turn off 'New world' logic and place starting positions
		#anywhere in the world. For some mods, a new world doesn't make sense.
		self.AllowNewWorld = True

		#Percent of land vs. water
		#LM - Exact Real Earth Value = 0.2889. Actual results vary depending on map size, meteors, and which landmass generator was used.
		# schramm: I raised this a bit for more playable area, and to counteract the usual meteor strikes from pangaea breaker
		self.landPercent = 0.38#0.307
  
		# percent of water that will be coasts (to a minimum of the # touching land)
		self.coastPercent = 0.01

		#Percentage of land squares high enough to be Peaks.
		self.PeakPercent = 0.149

		#Percentage of land squares high enough to be Hills or Peaks.
		self.HillPercent = 3*self.PeakPercent

		#Percentage of land squares cold enough to be Ice.
		self.IcePercent        = 0.170 # 0.220 desired, adjust so actual results come close to that

		#Percentage of land squares cold enough to be Ice, Permafrost, or Tundra.
		self.TundraPercent     = 0.12 + self.IcePercent # 0.44
		
		self.DesertMinPercent = self.TundraPercent + 0.05

		#Of the squares too warm to be Ice, Permafrost, or Tundra, percentage dry enough to be Desert.						   
		self.DesertPercent = 0.140 / (1.0 - self.TundraPercent) # desired 0.194

		#Of the squares too warm to be Ice, Permafrost, or Tundra, percentage dry enough to be Desert or Plains.
		#The remainder will be Grassland and Marsh.
		self.PlainsPercent = 0.16 / (1.0 - self.TundraPercent) + self.DesertPercent # 0.250
		
		# % of warm tiles without forest
		self.ForestFactor = 0.34

		#Percentage of high-rainfall Grassland squares hot enough to be Jungle.
		self.JunglePercent = 0.35

		#Percentage of Plains and sub-Jungle Grassland squares LOW enough to have Deciduous or Savannah Forest.
		#The remainder will have Evergreen Forest.
		self.DeciduousPercent = 0.475

		#Percentage of tundra wet enough to be taigo/boreal forest
		self.TaigaPercent = 0.767

		#Percentage of Plains forest tiles with too little rain for Deciduous forests.
		self.SavannahPercent = 0.409

		#Chance Forest and Jungle will be placed when their temperature and rainfall conditions are met.
		#Note there will still be plenty of tiles without tree coverage even when this is at maximum.
		#Use a value between 0.0 and 1.0.
		self.MaxTreeChance = 0.9
		self.MaxRiverTreeChance = 0.65

		self.WATER = 0
		self.LAND  = 1
		self.HILLS = 2
		self.PEAK  = 3

		self.GRASS      = 0
		self.MARSH      = 1
		self.PLAINS     = 2
		self.DESERT     = 3
		self.TUNDRA     = 4
		self.ICE        = 5
		self.COAST      = 6
		self.OCEAN      = 7

		#Chance a Forest will spawn as Bamboo instead. A tile must be Lush, Grassland, or Tundra, have sufficient rainfall, not be on a hill,
		#not be next to any water tiles, and be on one of the Old World landmasses (regardless of the map setting for starting locations).
		# self.BambooChance = 0.4

		#Percentage of Marsh tiles with enough rainfall to be Swamp.
		self.SwampPercent = 0.12

		#Latitudes that define the Tropical, Subtropical, Temperate, and Polar water temperature zones.
		# self.tropicalLatitude    = 12
		# self.subtropicalLatitude = 30
		# self.temperateLatitude   = 55

		#Tile width of the Sea Zone on medium and large world sizes. Sea is an intermediate water depth that occurs between Coast and Ocean.
		# self.mediumSeaWidth = 2
		# self.largeSeaWidth  = 3

		#The percent chance that Sea Grass (CoM Kelp) will appear in a Coast tile in the tropical through subpolar latitudes.
		self.SeaGrassChance = 0.04

		#Percentages of hot flat Grassland, cool flat Grassland, and Tundra squares wet enough to be Marsh.
		#The first category replaces Jungle tiles, and the last category represents summer melting.
		self.HotMarshPercent  = 0.10
		self.MidMarshPercent  = 0.05
		self.ColdMarshPercent = 0.03

		#Chance a Plains-Floodplains will appear. A tile must be Plains with a river next to it.
		self.PlainsFloodplainsPercent = 0.05
		self.GrassFloodplainsPercent = 0.01

		#Chance an Oasis will appear. A tile must be Desert or Dunes, not be on a hill, not be near another Oasis,
		#and be surrounded by Desert or Dunes on all sides. (Desert Lakes and Desert Peaks are allowed, but Coast is not.)
		self.OasisChance = 0.12
		
		#Chance Scrub will appear. A tile must be Desert, and not be directly next to any water tiles.
		self.ScrubPercent   = 0.237
							
		#Hotsprings chance
		self.HotspringsChance = 0.10

		#The percent chance that Islands, Reefs, and Coral will appear in a Coast tile.
		self.IslandChance = 0.025
		self.IslandChanceArchipelago = 0.2
		self.CoralChance = 0.036
		self.ReefChance = 0.036

		#This variable adjusts the amount of bonuses on the map. Values above 1.0 will add bonus bonuses.
		#People often want lots of bonuses, and for those people, this variable is definately a bonus.
		self.BonusBonus = 1.0

		#This value modifies LakeSizePerDrainage when a lake begins in desert
		self.DesertLakeModifier = 0.6

		#This value controls the amount of siltification in lakes when using the Default Civ4 SDK River Generator
		self.maxSiltPanSizeSDK = 5

		#This value controls the amount of siltification in lakes when using Cephalo's PerfectWorld 2 River Generator
		self.maxSiltPanSizePW2 = 0

		#This value sets the minimum altitude of lake depressions. They
		#generally look better higher up.
		self.minLakeAltitude = 0.0

		#Degrees latitude for the top and bottom of the map. This allows
		#for more specific climate zones
		self.topLatitude    = 90
		self.bottomLatitude = -90

		#Horse latitudes and polar fronts plus and minus in case you
		#want some zones to be compressed or emphasized.
		self.horseLatitude      = 30
		self.polarFrontLatitude = 60

		#Tropics of Cancer and Capricorn plus and minus respectively
		self.tropicsLatitude = 23

		#Monsoon uplift factor. This value is an ajustment so that monsoon uplift
		#matches geostrophic uplift.
		self.monsoonUplift = 500.0

		#Controls wrapping (not sure if this makes sense yet)
		self.WrapX = True
		self.WrapY = False

		#Too many meteors will simply destroy the Earth, and just
		#in case the meteor shower can't break the pangaea, this will also
		#prevent and endless loop.
		self.maximumMeteorCount = 15

		#Minimum size for a meteor strike that attemps to break pangaeas.
		#Don't bother to change this it will be overwritten depending on
		#map size.
		self.minimumMeteorSize = 6

		#---These values are for evaluating starting locations

		#Minimum number of hills in fat cross
		self.MinHillsInFC = 2

		#Max number of peaks in fat cross
		self.MaxPeaksInFC = 5

		#Max number of bad features(jungle) in fat cross
		self.MaxBadFeaturesInFC = 10

		#The following values are used for assigning starting locations. For now,
		#they have the same ratio that is found in CvPlot::getFoundValue
		self.FoodValue       = 16
		self.ProductionValue = 16
		self.CommerceValue   = 16

		#Coastal cities are important, how important is determined by this value.
		self.CoastalCityValueBonus = 1.0

		#River cities are important, how important is determined by this value.
		self.RiverCityValueBonus = 1.2

		#Hill cities are important, how important is determined by this value.
		self.HillCityValueBonus = 1.1

		#Secure resources are important, how important is determined by this value.
		self.StrategicBonusCityValueBonus = 1.1
		self.OtherBonusCityValueBonus     = 1.05

		#Bonus resources to add depending on difficulty settings
		self.SettlerBonus   = 2
		self.ChieftainBonus = 2
		self.WarlordBonus   = 1
		self.NobleBonus     = 1
		self.PrinceBonus    = 0
		self.MonarchBonus   = 0
		self.EmperorBonus   = 0
		self.ImmortalBonus  = 0
		self.DeityBonus     = 0
		self.SunriseSwordfishBonus = 0
		self.TwilightLlamaBonus    = 0
		self.DarkMongooseBonus     = 0

		#Decides whether to use the Python random generator or the one that is
		#intended for use with civ maps. The Python random has much higher precision
		#than the civ one. 53 bits for Python result versus 16 for getMapRand. The
		#rand they use is actually 32 bits, but they shorten the result to 16 bits.
		#However, the problem with using the Python random is that it may create
		#syncing issues for multi-player now or in the future, therefore it must
		#be optional.
		self.UsePythonRandom = True

		#Below here are static defines. If you change these, the map won't work.
		#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
		self.L  = 0 # lake (used for river mapping)
		self.N  = 1
		self.S  = 2
		self.E  = 3
		self.W  = 4
		self.NE = 5
		self.NW = 6
		self.SE = 7
		self.SW = 8
		self.O  = 9 # ocean (used for river mapping)
		self.NR  = 10 # no river (used for river mapping)

		self.NO_SEPARATION          = 0
		self.NORTH_SOUTH_SEPARATION = 1
		self.EAST_WEST_SEPARATION   = 2

		self.width  = 0
		self.height = 0

		self.minimumLandInChoke = 0.5


		##############################################################################
		## PW3 Settings
		##############################################################################
		
		# new world slicing
		self.minSizeNewWorldFrac = 0.3
		self.splitWidth = 4.0
		self.splitAttenuationFactor = 0.37
		
		#
		self.twistMinFreq = 0.01
		self.twistMaxFreq = 0.02
		self.twistVar     = 0.055
		self.mountainFreq = 0.1

		# Weight of the mountain elevation map versus the coastline elevation map.
		self.mountainWeight = 0.8
		
		##############################################################################
		## PWS Additions
		##############################################################################
		
		# general smoothing radius
		self.PWSclimeSmoothingRadius = 4
		
		# mean annual land temperature, equator: 30C (lowland, away from coast) (Manaus, Brazil ~28C @100m)
		# mean annual land temperature, antarctica: -30C (lowland, away from coast) (Plateua, Antartica -56.7C @3,666m)
		self.minimumTemp = -20.77
		self.maximumTemp = 29.0
		
		# max / min water temps
		self.maxWaterTempC = 35.0
		self.minWaterTempC = -10.0
		
		# max elevation
		self.maxElev = 5.1
		
		# temperature lapse rate (C vs elevation)
		self.tempLapse = 1.3 # C/km
		
		# oceant currents
		self.currentAttenuation = 1.0
		self.currentAmplFactor = 10.0
		
		# winds
		self.tempGradientFactor = 0.2
		
		# rains
		self.rainOverallFactor = 0.008 # adjusts amount of rain, vs spread of moisture (higher concentrates the rain)
		self.rainConvectionFactor = 0.07 # rain due to temperature
		self.rainOrographicFactor = 0.11 # rain due to elevation gradients
		self.rainFrontalFactor = 0.03 # rain due to temperature+wind gradients
		self.rainPerlinFactor = 0.05 # factor for random rainfall
		
		# River thresholds
		self.riverGlacierSourceFactor = 4.0
		self.minRiverBasin = 10
		self.riverLengthFactor = 4.0
		self.PWSriverthreshold = 1.0
		
		# lakes
		self.maxLakeSize = 9
		self.lakeSizeFactor = 0.25
		
		# continents
		self.contN = 15 # number of continental plates, wiki shows 15 major plates on earth
		self.contMinDens = 0.8 # minimum plate density (out of 1.0)
		self.contTwistAngle = -0.35
		self.contPlumeN = 15 # number of hotspot plume, wiki shows 9 major
		self.contSlideFactor = 0.4 #height of sliding faults compare to crushing faults
		self.contBoundaryRadius = 1.0 # radius of boundary anomalies
		self.contBoundaryLift = 0.2 # radius of boundary anomalies
		self.contBoundaryLiftRadius = 7 # radius of boundary anomalies
		self.contHotSpotPeriod = 10.5
		self.contHotSpotDecay = 6
		self.contHotSpotRadius = 4
		self.contHotSpotFactor = 0.38
		self.contDensFactor = 1.3 # factor for base height based on density
		self.contVelFactor = 4.0 # height change of plate due to velocity direction
		self.contBoundarySmooth = 7
		self.contBouyHeightFactor = 0.9 # height factor
		self.contBoundaryFactor = 3.5 #height of sliding faults compare to crushing faults
		self.contPerlinFactor = 0.7 # weight of perlin noise on map
		
		# features
		self.minBarePeaks = 0.2 # minimum percentage of peaks without forests
		self.MountainForestChance = 0.08 # chance of single forest square spreading to peak
		
		##############################################################################
		## END PWS Additions
		##############################################################################
		
		# These set the water temperature compression that creates the land/sea
		# seasonal temperature differences that cause monsoon winds.
		self.minWaterTemp = 0.1
		self.maxWaterTemp = 0.6

		# Strength of geostrophic rainfall versus monsoon rainfall
		self.geostrophicFactor              = 3.0
		self.geostrophicLateralWindStrength = 0.6

		# Wind Zones
		self.NOZONE     = -1
		self.NPOLAR     = 0
		self.NTEMPERATE = 1
		self.NEQUATOR   = 2
		self.SEQUATOR   = 3
		self.STEMPERATE = 4
		self.SPOLAR     = 5

		# Fill in any lakes smaller than this. It looks bad to have large
		# river systems flowing into a tiny lake.
		self.minOceanSize = 50

		# Crazy rain tweaking variables. I wouldn't touch these if I were you.

		# Minimum amount of rain dropped by default before other factors
		# add to the amount of rain dropped
		self.minimumRainCost = 0.0001
		self.upLiftExponent  = 4
		self.polarRainBoost  = 0.00005

		# These attenuation factors lower the altitude of the map edges. This is
		# currently used to prevent large continents in the uninhabitable polar
		# regions. East/west attenuation is set to zero, but modded maps may
		# have need for them.
		self.northAttenuationFactor = 0.0
		self.northAttenuationRange  = 0.0 #percent of the map height.
		self.southAttenuationFactor = 0.0
		self.southAttenuationRange  = 0.0

		# east west attenuation may be desired for flat maps.
		self.eastAttenuationFactor = 0.0
		self.eastAttenuationRange  = 0.0 #percent of the map width.
		self.westAttenuationFactor = 0.0
		self.westAttenuationRange  = 0.0

		#This value controls the number of mid-altitude lake depressions per map square.
		#It will become a lake if enough water flows into the depression.
		self.numberOfLakesPerPlot3 = 0.008

		#How many squares are added to a lake for each unit of drainage flowing into it.
		self.LakeSizePerDrainage3 = 30.0

		#This value is used to decide if enough water has accumulated to form a river.
		#A lower value creates more rivers over the entire map.
		self.RiverThreshold3 = 0.03


		##############################################################################
		## PW2 Settings
		##############################################################################

		#Height and Width of main climate and height maps. This does not
		#reflect the resulting map size. Both dimensions( + 1 if wrapping in
		#that dimension = False) must be evenly divisble by self.hmMaxGrain
		self.hmWidth  = 144
		self.hmHeight = 97

		#Size of largest map increment to begin midpoint displacement. Must
		#be a power of 2.
		self.hmMaxGrain = 16

		#These are not mountain peaks, but points on the height map initialized
		#to 1.0 before the midpoint displacement process begins. This sets the
		#percentage of 'peaks' for points that are not on the grain margin.
		self.hmInitialPeakPercent = 0.3

		#Scales the heuristic for random midpoint displacement. A higher number
		#will create more noise(bumpy), a smaller number will make less
		#noise(smooth).
		self.hmNoiseLevel = 2.0

		#Number of tectonic plates
		self.hmNumberOfPlates = int(float(self.hmWidth * self.hmHeight) * 0.0016)

		#Influence of the plate map, or how much of it is added to the height map.
		self.plateMapScale = 1.1

		#Minimun distance from one plate seed to another
		self.minSeedRange = 15

		#Minimum distance from a plate seed to edge of map
		self.minEdgeRange = 5

		#Chance for plates to grow. Higher chance tends to make more regular
		#shapes. Lower chance makes more irregular shapes and takes longer.
		self.plateGrowthChanceX = 0.3
		self.plateGrowthChanceY = 0.3

		#This sets the amount that tectonic plates differ in altitude.
		self.plateStagger = 0.1

		#This sets the max amount a plate can be staggered up to on the heightmap
		self.plateStaggerRange = 1.0

		#This is the chance for a plate to sink into the water when it is on map edge
		self.chanceForWaterEdgePlate = 0.45

		#This is the frequency of the cosine ripple near plate boundaries.
		self.rippleFrequency = 0.5

		#This is the amplitude of the ripples near plate boundaries.
		self.rippleAmplitude = 0.75

		#This is the amount of noise added to the plate map.
		self.plateNoiseFactor = 1.2

		#Filter size for altitude smoothing and distance finding. Must be
		#odd number
		self.distanceFilterSize = 5

		#It is necessary to eliminate small inland lakes during the initial
		#heightmap generation. Keep in mind this number is in relation to
		#the initial large heightmap (mc.hmWidth, mc.hmHeight) before the
		#shrinking process
		self.minInlandSeaSize = 100

		#Option to divide map into two continents as far as the midpoint
		#displacement is concerned. For guaranteed continent separation, further
		#steps will be needed but this option will cause more ocean in the
		#middle of the map. The possible choices are 0 = NO_SEPARATION,
		#1 = NORTH_SOUTH_SEPARATION and 2 = EAST_WEST_SEPARATION.
		self.hmSeparation = 0

		#Creates a water margin around the map edges. 
		self.northMargin = False
		self.southMargin = False
		self.eastMargin  = False
		self.westMargin  = False

		#If you sink the margins all the way to 0.0, they become too obvious.
		#This variable sets the maximum amount of sinking
		self.hmMarginDepth = 0.6

		#Margin of ocean around map edge when not wrapping and also through
		#middle when using separation.
		self.hmGrainMargin = 2

		#After generating the heightmap, bands of ocean can be added to the map
		#to allow a more consistent climate generation. These bands are useful
		#if you are generating part of a world where the weather might be coming
		#in from off the map. These bands can be kept if needed or cropped off
		#later in the process.
		self.northWaterBand = 0
		self.southWaterBand = 0
		self.eastWaterBand  = 0
		self.westWaterBand  = 0

		#These variables are intended for use with the above water band variables
		#but you can crop the map edge after climate generation for any reason.
		self.northCrop = 0
		self.southCrop = 0
		self.eastCrop  = 0
		self.westCrop  = 0

		#Oceans are slow to gain and lose heat, so the max and min temps
		#are reduced and raised by this much.
		self.oceanTempClamp = 0.1

		#Filter size for temperature smoothing. Must be odd number
		self.filterSize = 15

		#This sets the amount of heat lost at the highest altitude. 1.0 loses all heat
		#0.0 loses no heat.
		self.heatLostAtOne = 1.0

		#This value is an exponent that controls the curve associated with
		#temperature loss. Higher values create a steeper curve.
		self.temperatureLossCurve = 1.3

		#This value controls the number of mid-altitude lake depressions per
		#map square. It will become a lake if enough water flows into the
		#depression.
		self.numberOfLakesPerPlot2 = 0.003

		#How many squares are added to a lake for each unit of drainage flowing into it.
		self.LakeSizePerDrainage2 = 8.0

		#This value is used to decide if enough water has accumulated to form a river.
		#A lower value creates more rivers over the entire map.
		self.RiverThreshold2 = 0.25


		##############################################################################
		## Mongoose Settings
		##############################################################################

		# Factors to modify mc.landPercent by if a Low or High Sea Level is chosen
		self.SeaLevelFactor1 = 1.75
		self.SeaLevelFactor2 = 0.75
		self.SeaLevelFactor3 = 2.5
		self.SeaLevelFactor4 = 0.5


		##############################################################################
		## Fuyu Settings
		##############################################################################

		#This variable adjusts the maximun number of identical bonuses to be placed in a
		#single group. People tend not to like all instances of a bonus type to be found within
		#a single 3x3 area. When set to -1 (default), the maximum group size is between 3 and 6,
		#based on WorldSize. When set to 0, the maximum group size is a random number between
		# zero and (number of players). When set to 1, this will disable all bonus grouping.
		self.BonusMaxGroupSize = -1

		#Randomly allows strategic bonuses to be used to sweeten starting positions.
		#(Chance per starting position to allow 1 Classical Era or earlier strategic resource)
		self.allowWonderBonusChance = 0.0

		#Randomly allows bonuses with continent limiter to be used to sweeting starting positions.
		#(Chance per attempt to place an area-restricted resource in the wrong area)
		self.ignoreAreaRestrictionChance = 0.0


	def initInGameOptions(self):
		gc = CyGlobalContext()
		mmap = gc.getMap()
		# Sea Level
		self.SeaLevel          = mmap.getCustomMapOption(0)
		# Landmass Generator
		self.LandmassGenerator = mmap.getCustomMapOption(1)
		# Hill/Peak Style
		self.HillPeakStyle     = mmap.getCustomMapOption(2)
		# Climate System
		self.ClimateSystem     = mmap.getCustomMapOption(3)
		# River Generator
		self.RiverGenerator    = mmap.getCustomMapOption(4)
		# Pangaea Rules
		self.AllowPangeas      = mmap.getCustomMapOption(5)
		# Wrap Options
		selectionID            = mmap.getCustomMapOption(6)
		# New World Rules
		self.AllowNewWorld     = mmap.getCustomMapOption(7)

		if selectionID == 0:
			self.eastWaterBand  = 0
			self.westWaterBand  = 0
			self.eastCrop       = 0
			self.westCrop       = 0
		elif selectionID == 1:
			self.WrapY = True
			self.hmHeight -= 1
			self.northWaterBand = 0
			self.southWaterBand = 0
			self.eastWaterBand  = 0
			self.westWaterBand  = 0
			self.northCrop      = 0
			self.southCrop      = 0
			self.eastCrop       = 0
			self.westCrop       = 0
		elif selectionID == 2:
			self.WrapX = False
			self.hmWidth += 1

		self.optionsString = "Map Options:\n"
		if self.SeaLevel == 0:
			string = "Normal"
		elif self.SeaLevel == 1:
			string = "Low"
		elif self.SeaLevel == 2:
			string = "High"
		elif self.SeaLevel == 3:
			string = "Land"
		else:
			string = "Water"
		self.optionsString += "Sea Level = " + string + "\n"
		if self.LandmassGenerator == 0:
			string = "PW3 (Sqr)"
		elif self.LandmassGenerator == 1:
			string = "PW3 (Hex)"
		elif self.LandmassGenerator == 2:
			string = "PW2"
		else:
			string = "PWS"
		self.optionsString += "Landmass Generator = " + string + "\n"
		if self.HillPeakStyle == 0:
			string = "Slope"
		else:
			string = "Height"
		self.optionsString += "Hill/Peak Style = " + string + "\n"
		if self.ClimateSystem == 0:
			string = "PWS"
		elif self.ClimateSystem == 1:
			string = "PW3"
		else:
			string = "PW2"
		self.optionsString += "Climate System = " + string + "\n"
		if self.RiverGenerator == 0:
			string = "Civ4"
		elif self.RiverGenerator == 1:
			string = "PW2"
		else:
			string = "PWS"
		self.optionsString += "River Generator = " + string + "\n"
		if self.AllowPangeas:
			string = "True"
		else:
			string = "False"
		self.optionsString += "Allow Pangeas = " + string + "\n"
		if self.WrapX:
			if not self.WrapY:
				string = "Cylindrical"
			else:
				string = "Toroidal"
		else:
			string = "Flat"
		self.optionsString += "World Wrap = " + string + "\n"
		if self.AllowNewWorld:
			string = "True"
		else:
			string = "False"
		self.optionsString += "Allow New World = " + string + "\n"

mc = MapConstants()

##############################################################################
## PW2/PW3 Random
##############################################################################

class PythonRandom:
	def __init__(self):
		return


	def seed(self):
		#Python randoms are not usable in network games.
		#AIAndy - I disagree. Python randoms are deterministic so the only important thing is to seed from a synchronized source like MapRand.
		if mc.UsePythonRandom:
			if CyGame().isNetworkMultiPlayer():
				#AIAndy - seed Python random with MapRand
				gc = CyGlobalContext()
				self.mapRand = gc.getGame().getMapRand()
				seedValue = self.mapRand.get(65535, "Seeding mapRand - FairWeather.py")
				seed(seedValue)
				self.seedString = "Random seed (Using getMapRand) for this map is %(s)20d" % {"s" :seedValue}
			else:
				#Python 'long' has unlimited precision, while the random generator
				#has 53 bits of precision, so I'm using a 53 bit integer to seed the map!
				seed() #Start with system time
				seedValue = randint(0, 9007199254740991)
				seed(seedValue)
				self.seedString = "Random seed (Using Python rands) for this map is %(s)20d" % {"s" :seedValue}
		else:
			gc = CyGlobalContext()
			self.mapRand = gc.getGame().getMapRand()
			seedValue = self.mapRand.get(65535, "Seeding mapRand - FairWeather.py")
			self.mapRand.init(seedValue)
			self.seedString = "Random seed (Using getMapRand) for this map is %(s)20d" % {"s" :seedValue}


	def random(self):
		if mc.UsePythonRandom:
			return random()
		else:
			#This formula is identical to the getFloat function in CvRandom. It
			#is not exposed to Python so I have to recreate it.
			fResult = float(self.mapRand.get(65535, "Getting float -FairWeather.py")) / float(65535)
			return fResult


	def randint(self, rMin, rMax):
		#if rMin and rMax are the same, then return the only option
		if rMin == rMax:
			return rMin
		#returns a number between rMin and rMax inclusive
		if mc.UsePythonRandom:
			return randint(rMin, rMax)
		else:
			#mapRand.get() is not inclusive, so we must make it so
			return rMin + self.mapRand.get(rMax + 1 - rMin, "Getting a randint - FairWeather.py")

PRand = PythonRandom()

##############################################################################
## PW2/PW3 AreaMap
##############################################################################

class AreaMap:
	def __init__(self, width, height, b8connected, bSwitch4Or8OnFalseMatch):
		self.width  = width
		self.height = height
		self.length = self.width * self.height
		self.data   = array('i')
		for i in range(self.length):
			self.data.append(0)
		self.b8connected = b8connected
		self.bSwitch4Or8OnFalseMatch = bSwitch4Or8OnFalseMatch


	def defineAreas(self, matchFunction):
		self.areaList = list()
		areaID = 0
		#make sure map is erased in case it is used multiple times
		for i in range(self.length):
			self.data[i] = 0
		for i in range(self.length):
			if self.data[i] == 0: #not assigned to an area yet
				areaID += 1
				areaSize, avgX, avgY, bWater = self.fillArea(i, areaID, matchFunction)
				area = Area(areaID, areaSize, avgX, avgY, bWater)
				self.areaList.append(area)


	def getAreaByID(self, areaID):
		for i in range(len(self.areaList)):
			if self.areaList[i].ID == areaID:
				return self.areaList[i]
		return None


	def getOceanID(self):
		self.areaList.sort(lambda x, y:cmp(x.size, y.size))
		self.areaList.reverse()
		for a in self.areaList:
			if a.water:
				return a.ID


	def getIndex(self, x, y):
		if mc.WrapX:
			xx = x % self.width
		elif x < 0 or x >= self.width:
			return -1
		else:
			xx = x
		if mc.WrapY:
			yy = y % self.height
		elif y < 0 or y >= self.height:
			return -1
		else:
			yy = y
		return yy * self.width + xx


	def fillArea(self, index, areaID, matchFunction):
		#first divide index into x and y
		y = index / self.width
		x = index % self.width
		#We check 8 neigbors for land,but 4 for water. This is because
		#the game connects land squares diagonally across water, but
		#water squares are not passable diagonally across land
		self.segStack = list()
		self.size   = 0
		self.totalX = 0
		self.totalY = 0
		bWater = matchFunction(x, y)
		#place seed on stack for both directions
		seg = LineSegment(y, x, x, 1)
		self.segStack.append(seg)
		seg = LineSegment(y + 1, x, x, -1)
		self.segStack.append(seg) 
		while(len(self.segStack) > 0):
			seg = self.segStack.pop()
			self.scanAndFillLine(seg, areaID, bWater, matchFunction)
		#LM - set landmass position values
		avgX = float(self.totalX) / float(self.size)
		avgY = float(self.totalY) / float(self.size)
		if avgX < 0:
			avgX += self.width
		elif avgX >= self.width:
			avgX -= self.width
		if avgY < 0:
			avgY += self.height
		elif avgY >= self.height:
			avgY -= self.height
		return self.size, avgX, avgY, bWater


	def scanAndFillLine(self, seg, areaID, bWater, matchFunction):
		#check for y + dy being off map
		i = self.getIndex(seg.xLeft, seg.y + seg.dy)
		if i < 0:
			return
		debugReport = False
		#for land tiles we must look one past the x extents to include
		#8-connected neighbors
		if self.b8connected:
			if self.bSwitch4Or8OnFalseMatch and bWater:
				landOffset = 0
			else:
				landOffset = 1
		else:
			if self.bSwitch4Or8OnFalseMatch and bWater:
				landOffset = 1
			else:
				landOffset = 0
		lineFound = False
		#first scan and fill any left overhang
		if mc.WrapX:
			xStop = 0 - (self.width * 20)
		else:
			xStop = -1
		for xLeftExtreme in range(seg.xLeft - landOffset, xStop, -1):
			i = self.getIndex(xLeftExtreme, seg.y + seg.dy)
			if self.data[i] == 0 and bWater == matchFunction(xLeftExtreme, seg.y + seg.dy):
				self.data[i] = areaID
				self.size += 1
				#LM - set landmass position values
				self.totalX += xLeftExtreme
				self.totalY += seg.y + seg.dy
				lineFound = True
			else:
				#if no line was found, then xLeftExtreme is fine, but if
				#a line was found going left, then we need to increment
				#xLeftExtreme to represent the inclusive end of the line
				if lineFound:
					xLeftExtreme += 1
				break
		#now scan right to find extreme right, place each found segment on stack
		xRightExtreme = seg.xLeft #needed sometimes? one time it was not initialized before use.
		if mc.WrapX:
			xStop = self.width * 20
		else:
			xStop = self.width
		for xRightExtreme in range(seg.xLeft + lineFound - landOffset, xStop, 1):
			i = self.getIndex(xRightExtreme, seg.y + seg.dy)
			if self.data[i] == 0 and bWater == matchFunction(xRightExtreme, seg.y + seg.dy):
				self.data[i] = areaID
				self.size   += 1
				#LM - set landmass position values
				self.totalX += xRightExtreme
				self.totalY += seg.y + seg.dy
				if not lineFound:
					lineFound = True
					xLeftExtreme = xRightExtreme #starting new line
			elif lineFound: #found the right end of a line segment!				
				lineFound = False
				#put same direction on stack
				newSeg = LineSegment(seg.y + seg.dy, xLeftExtreme, xRightExtreme - 1, seg.dy)
				self.segStack.append(newSeg)
				#determine if we must put reverse direction on stack
				if xLeftExtreme < seg.xLeft or xRightExtreme >= seg.xRight:
					#out of shadow so put reverse direction on stack also
					newSeg = LineSegment(seg.y + seg.dy, xLeftExtreme, xRightExtreme - 1, -seg.dy)
					self.segStack.append(newSeg)
					if debugReport:
						print "opposite direction to stack",str(newSeg)
				if xRightExtreme >= seg.xRight + landOffset:
					if debugReport:
						print "finished with line"
					break #past the end of the parent line and this line ends
			elif not lineFound and xRightExtreme >= seg.xRight + landOffset:
				break #past the end of the parent line and no line found
			else:
				continue #keep looking for more line segments
		if lineFound: #still a line needing to be put on stack
			if debugReport:
				print "still needing to stack some segs"
			lineFound = False
			#put same direction on stack
			newSeg = LineSegment(seg.y + seg.dy, xLeftExtreme, xRightExtreme - 1, seg.dy)
			self.segStack.append(newSeg)
			if debugReport:
				print str(newSeg)
			#determine if we must put reverse direction on stack
			if xLeftExtreme < seg.xLeft or xRightExtreme - 1 > seg.xRight:
				#out of shadow so put reverse direction on stack also
				newSeg = LineSegment(seg.y + seg.dy, xLeftExtreme, xRightExtreme - 1, -seg.dy)
				self.segStack.append(newSeg)

class LineSegment:
	def __init__(self, y, xLeft, xRight, dy):
		self.y  = y
		self.dy = dy
		self.xLeft  = xLeft
		self.xRight = xRight


	def __str__ (self):
		string = "y = %(y)3d, xLeft = %(xl)3d, xRight = %(xr)3d, dy = %(dy)2d" % {'y':self.y, 'xl':self.xLeft, 'xr':self.xRight, 'dy':self.dy}
		return string

class Area:
	def __init__(self, iD, size, avgX, avgY, water):
		self.ID       = iD
		self.size     = size
		self.avgX     = avgX
		self.avgY     = avgY
		self.distance = 0.0
		self.water    = water


	def __str__(self):
		string = "{ID = %(i)4d, size = %(s)4d, water = %(w)1d}" % {'i':self.ID, 's':self.size, 'w':self.water}
		return string

class AreaPlot:
	def __init__(self, x, y):
		self.x = x
		self.y = y
		self.avgDistance = -1

##############################################################################
## PW3 FloatMap
##
## This is for storing 2D map data. The 'data' field is a zero based, one
## dimensional array. To access map data by x and y coordinates, use the
## GetIndex method to obtain the 1D index, which will handle any needs for
## wrapping in the x and y directions.
##############################################################################

class FloatMap:
	def __init__(self):
		return


	def initialize(self, width, height, wrapX, wrapY):
		self.wrapX  = wrapX
		self.wrapY  = wrapY
		self.width  = width
		self.height = height
		self.length = self.width * self.height
		##These fields are used to access only a subset of the map
		##with the GetRectIndex function. This is useful for
		##making Perlin noise wrap without generating separate
		##noise fields for each octave
		self.rectX = 0
		self.rectY = 0
		self.rectWidth  = self.width
		self.rectHeight = self.height
		self.data = []
		for i in range(self.length):
			self.data.append(0.0)


	def GetIndex(self, x, y):
		if self.wrapX:
			xx = x % self.width
		elif x < 0 or x > self.width - 1:
			return -1
		else:
			xx = x
		if self.wrapY:
			yy = y % self.height
		elif y < 0 or y > self.height - 1:
			return -1
		else:
			yy = y
		return yy * self.width + xx


	def GetXYFromIndex(self, i):
		x = i % self.width
		y = (i - x) / self.width
		return x, y


	##quadrants are labeled
	##A B
	##D C
	def GetQuadrant(self, x, y):
		if x < self.width / 2:
			if y < self.height / 2:
				return "A"
			else:
				return "D"
		else:
			if y < self.height / 2:
				return "B"
			else:
				return "C"


	##Gets an index for x and y based on the current
	##rect settings. x and y are local to the defined rect.
	##Wrapping is assumed in both directions
	def GetRectIndex(self, x, y):
		xx = x % self.rectWidth
		yy = y % self.rectHeight
		xx = self.rectX + xx
		yy = self.rectY + yy
		return self.GetIndex(xx, yy)


	def Normalize(self):
		##find highest and lowest values
		maxAlt = -1000.0
		minAlt =  1000.0
		for i in range(self.length):
			alt = self.data[i]
			if alt > maxAlt:
				maxAlt = alt
			if alt < minAlt:
				minAlt = alt
		##subtract minAlt from all values so that
		##all values are zero and above
		for i in range(self.length):
			self.data[i] = self.data[i] - minAlt
		##subract minAlt also from maxAlt
		maxAlt = maxAlt - minAlt
		##determine and apply scaler to whole map
		if maxAlt == 0.0:
			scaler = 0.0
		else:
			scaler = 1.0 / maxAlt
		for i in range(self.length):
			self.data[i] = self.data[i] * scaler


	def GenerateNoise(self):
		for i in range(self.length):
			self.data[i] = PRand.random()


	def GenerateBinaryNoise(self):
		for i in range(self.length):
			self.data[i] = PRand.randint(0, 1)


	def GetLatitudeForY(self, y):
		if mc.LandmassGenerator == 2:
			if y > self.height - mc.northCrop:
				return mc.topLatitude
			elif y < mc.southCrop:
				return mc.bottomLatitude
			degreesPerDY = float(mc.topLatitude - mc.bottomLatitude) / float(self.height - mc.northCrop - mc.southCrop)
			return mc.bottomLatitude + round(float(y - mc.southCrop) * degreesPerDY)
		else:
			#AIAndy Bugfix - float division
			return mc.bottomLatitude + ((float(mc.topLatitude - mc.bottomLatitude) * float(y)) / float(self.height))


	def GetZone(self, y):
		if y < 0 or y >= self.height:
			return mc.NOZONE
		lat = self.GetLatitudeForY(y)
		if lat >= mc.polarFrontLatitude:
			return mc.NPOLAR
		elif lat >= mc.horseLatitude:
			return mc.NTEMPERATE
		elif lat >= 0.0:
			return mc.NEQUATOR
		elif lat >= -mc.horseLatitude:
			return mc.SEQUATOR
		elif lat >= -mc.polarFrontLatitude:
			return mc.STEMPERATE
		else:
			return mc.SPOLAR


	def GetYFromZone(self, zone, bTop):
		if bTop:
			y = self.height - 1
			while y >= 0:
				if zone == self.GetZone(y):
					return y
				y -= 1
		else:
			for y in range(self.height):
				if zone == self.GetZone(y):
					return y
		return -1


	def GetGeostrophicWindDirections(self, zone):
		if zone == mc.NPOLAR:
			return mc.SW, mc.W
		elif zone == mc.NTEMPERATE:
			return mc.NE, mc.E
		elif zone == mc.NEQUATOR:
			return mc.SW, mc.W
		elif zone == mc.SEQUATOR:
			return mc.NW, mc.W
		elif zone == mc.STEMPERATE:
			return mc.SE, mc.E
		else:
			return mc.NW, mc.W
		return -1, -1


	def GetGeostrophicPressure(self, lat):
		if lat > mc.polarFrontLatitude:
			latRange   = 90.0 - mc.polarFrontLatitude
			latPercent = (lat - mc.polarFrontLatitude) / latRange
			pressure   = 1.0 - latPercent
		elif lat >= mc.horseLatitude:
			latRange   = mc.polarFrontLatitude - mc.horseLatitude
			latPercent = (lat - mc.horseLatitude) / latRange
			pressure   = latPercent
		elif lat >= 0.0:
			latRange   = mc.horseLatitude - 0.0
			latPercent = (lat - 0.0) / latRange
			pressure   = 1.0 - latPercent
		elif lat > -mc.horseLatitude:
			latRange   = 0.0 + mc.horseLatitude
			latPercent = (lat + mc.horseLatitude) / latRange
			pressure   = latPercent
		elif lat >= -mc.polarFrontLatitude:
			latRange   = -mc.horseLatitude + mc.polarFrontLatitude
			latPercent = (lat + mc.polarFrontLatitude) / latRange
			pressure   = 1.0 - latPercent
		else:
			latRange   = -mc.polarFrontLatitude + 90.0
			latPercent = (lat + 90.0) / latRange
			pressure   = latPercent
		return pressure


	def ApplyFunction(self, func):
		for i in range(self.length):
			self.data[i] = func(self.data[i])
		
	def GetAverageInHex(self, x, y, radius):
		list = self.getCirclePoints(x, y, radius)
		avg = 0.0
		count = 0
		for n in range(len(list)):
			hex = list[n]
			i = self.GetIndex(hex.x, hex.y)
			if i>=0:
				avg = avg + self.data[i]
				count += 1
		avg = avg / count
		return avg
		
	def getCirclePoints(self, xCenter, yCenter, radius):
		circlePointList = list()
		circlePointList.append(CirclePoint(xCenter, yCenter))
		for x in range(-radius,radius+1):
			for y in range(-radius,radius+1):
				if round(math.sqrt(x**2+y**2)) <= radius:
					circlePointList.append(CirclePoint(xCenter+x, yCenter+y))
		return circlePointList

	# def GetAverageInHex(self, x, y, radius):
		# list = self.getCirclePoints(x, y, radius)
		# avg = 0.0
		# for n in range(len(list)):
			# hex = list[n]
			# i = self.GetIndex(hex.x, hex.y)
			# avg = avg + self.data[i]
		# avg = avg / len(list)
		# return avg
	
	# def getCirclePoints(self, xCenter, yCenter, radius):
		# circlePointList = list()
		# circlePointList.append(CirclePoint(xCenter, yCenter))
		# for x in range(-radius,radius+1):
			# if self.wrapX:
				# x = (xCenter+x)%self.width - xCenter
			# else:
				# if (xCenter+x)<0 or (xCenter+x)>=self.width:
					# continue
			# for y in range(-radius,radius+1):
				# if self.wrapY:
					# y = (yCenter+y)%self.height - yCenter
				# else:
					# if (yCenter+y)<0 or (yCenter+y)>=self.height:
						# continue
				# if round(math.sqrt(x**2+y**2)) <= radius:
					# circlePointList.append(CirclePoint(xCenter+x, yCenter+y))
		# return circlePointList

	def GetStdDevInHex(self, x, y, radius):
		list = pb.getCirclePoints(x, y, radius)
		avg = 0.0
		for n in range(len(list)):
			hex = list[n]
			i = self.GetIndex(hex.x, hex.y)
			avg = avg + self.data[i]
		avg = avg / len(list)
		deviation = 0.0
		for n in range(len(list)):
			hex = list[n]
			i = self.GetIndex(hex.x, hex.y)
			sqr = self.data[i] - avg
			deviation = deviation + (sqr * sqr)
		deviation = math.sqrt(deviation / len(list))
		return deviation


	def Smooth(self, radius):
		dataCopy = list(self.data)
		for y in range(self.height):
			for x in range(self.width):
				i = self.GetIndex(x, y)
				dataCopy[i] = self.GetAverageInHex(x, y, radius)
		self.data = dataCopy


	def Deviate(self, radius):
		dataCopy = {}
		for y in range(self.height):
			for x in range(self.width):
				i = self.GetIndex(x, y)
				dataCopy[i] = self.GetStdDevInHex(x, y, radius)
		self.data = dataCopy


	def IsOnMap(self, x, y):
		i = self.GetIndex(x, y)
		if i == -1:
			return False
		return True
	
	def twistMap(self, angle):
		mapCopy = list(self.data)
		for y in range(self.height):
			for x in range(self.width):
				i = self.GetIndex(x,y)
				xnew = x + int(y*math.tan(angle))
				ii = self.GetIndex(xnew,y)
				if ii >= 0:
					mapCopy[ii] = self.data[i]
		self.data = list(mapCopy)

##############################################################################
## PW3 Interpolation and Perlin
##############################################################################

def CubicInterpolate(v0, v1, v2, v3, mu):
	mu2 = mu * mu
	a0 = v3 - v2 - v0 + v1
	a1 = v0 - v1 - a0
	a2 = v2 - v0
	a3 = v1
	return (a0 * mu * mu2 + a1 * mu2 + a2 * mu + a3)

def BicubicInterpolate(v, muX, muY):
	a0 = CubicInterpolate(v[1],  v[2],  v[3],  v[4],  muX)
	a1 = CubicInterpolate(v[5],  v[6],  v[7],  v[8],  muX)
	a2 = CubicInterpolate(v[9],  v[10], v[11], v[12], muX)
	a3 = CubicInterpolate(v[13], v[14], v[15], v[16], muX)
	return CubicInterpolate(a0, a1, a2, a3, muY)

def CubicDerivative(v0, v1, v2, v3, mu):
	mu2 = mu * mu
	a0 = v3 - v2 - v0 + v1
	a1 = v0 - v1 - a0
	a2 = v2 - v0
	return ((3 * a0 * mu2) + (2 * a1 * mu + a2))

def BicubicDerivative(v, muX, muY):
	a0 = CubicInterpolate(v[1],  v[2],  v[3],  v[4],  muX)
	a1 = CubicInterpolate(v[5],  v[6],  v[7],  v[8],  muX)
	a2 = CubicInterpolate(v[9],  v[10], v[11], v[12], muX)
	a3 = CubicInterpolate(v[13], v[14], v[15], v[16], muX)
	return CubicDerivative(a0, a1, a2, a3, muY)

def GetInterpolatedValue(X, Y, srcMap):
	##This function gets a smoothly interpolated value from srcMap.
	##x and y are non-integer coordinates of where the value is to
	##be calculated, and wrap in both directions. srcMap is an object
	##of type FloatMap.
	points = {}
	fractionX = X - math.floor(X)
	fractionY = Y - math.floor(Y)
	##wrappedX and wrappedY are set to -1,-1 of the sampled area
	##so that the sample area is in the middle quad of the 4x4 grid
	wrappedX = ((math.floor(X) - 1) % srcMap.rectWidth)  + srcMap.rectX
	wrappedY = ((math.floor(Y) - 1) % srcMap.rectHeight) + srcMap.rectY
	for pY in range(4):
		y = pY + wrappedY
		for pX in range(4):
			x = pX + wrappedX
			srcIndex = srcMap.GetRectIndex(x, y)
			points[(pY * 4 + pX) + 1] = srcMap.data[int(srcIndex)]
	finalValue = BicubicInterpolate(points, fractionX, fractionY)
	return finalValue

def GetDerivativeValue(X, Y, srcMap):
	points = {}
	fractionX = X - math.floor(X)
	fractionY = Y - math.floor(Y)
	##wrappedX and wrappedY are set to -1,-1 of the sampled area
	##so that the sample area is in the middle quad of the 4x4 grid
	wrappedX = ((math.floor(X) - 1) % srcMap.rectWidth)  + srcMap.rectX
	wrappedY = ((math.floor(Y) - 1) % srcMap.rectHeight) + srcMap.rectY
	for pY in range(4):
		y = pY + wrappedY
		for pX in range(4):
			x = pX + wrappedX
			srcIndex = srcMap.GetRectIndex(x, y)
			points[(pY * 4) + pX + 1] = srcMap.data[int(srcIndex)]
	finalValue = BicubicDerivative(points, fractionX, fractionY)
	return finalValue

def GetPerlinNoise(x, y, destMapWidth, destMapHeight, initialFrequency, initialAmplitude, amplitudeChange, octaves, noiseMap):
	##This function gets Perlin noise for the destination coordinates. Note
	##that in order for the noise to wrap, the area sampled on the noise map
	##must change to fit each octave.
	finalValue = 0.0
	frequency = initialFrequency
	amplitude = initialAmplitude
	##slight adjustment for seamless wrapping
	for i in range(1, octaves + 1):
		if noiseMap.wrapX:
			noiseMap.rectX = math.floor(noiseMap.width / 2 - (destMapWidth * frequency) / 2)
			noiseMap.rectWidth = max(math.floor(destMapWidth * frequency), 1)
			frequencyX = noiseMap.rectWidth / destMapWidth
		else:
			noiseMap.rectX = 0
			noiseMap.rectWidth = noiseMap.width
			frequencyX = frequency
		if noiseMap.wrapY:
			noiseMap.rectY = math.floor(noiseMap.height / 2 - (destMapHeight * frequency) / 2)
			noiseMap.rectHeight = max(math.floor(destMapHeight * frequency), 1)
			frequencyY = noiseMap.rectHeight / destMapHeight
		else:
			noiseMap.rectY = 0
			noiseMap.rectHeight = noiseMap.height
			frequencyY = frequency
		finalValue = finalValue + GetInterpolatedValue(x * frequencyX, y * frequencyY, noiseMap) * amplitude
		frequency = frequency * 2.0
		amplitude = amplitude * amplitudeChange
	finalValue = finalValue / octaves
	return finalValue

def GetPerlinDerivative(x, y, destMapWidth, destMapHeight, initialFrequency, initialAmplitude, amplitudeChange, octaves, noiseMap):
	finalValue = 0.0
	frequency = initialFrequency
	amplitude = initialAmplitude
	##slight adjustment for seamless wrapping
	for i in range(1, octaves + 1):
		if noiseMap.wrapX:
			noiseMap.rectX = math.floor(noiseMap.width / 2 - (destMapWidth * frequency) / 2)
			noiseMap.rectWidth = math.floor(destMapWidth * frequency)
			frequencyX = noiseMap.rectWidth/destMapWidth
		else:
			noiseMap.rectX = 0
			noiseMap.rectWidth = noiseMap.width
			frequencyX = frequency
		if noiseMap.wrapY:
			noiseMap.rectY = math.floor(noiseMap.height / 2 - (destMapHeight * frequency) / 2)
			noiseMap.rectHeight = math.floor(destMapHeight * frequency)
			frequencyY = noiseMap.rectHeight/destMapHeight
		else:
			noiseMap.rectY = 0
			noiseMap.rectHeight = noiseMap.height
			frequencyY = frequency
		finalValue = finalValue + GetDerivativeValue(x * frequencyX, y * frequencyY, noiseMap) * amplitude
		frequency = frequency * 2.0
		amplitude = amplitude * amplitudeChange
	finalValue = finalValue / octaves
	return finalValue

def GenerateTwistedPerlinMap(width, height, wrapX, wrapY, minFreq, maxFreq, varFreq):
	inputNoise = FloatMap()
	freqMap    = FloatMap()
	twistMap   = FloatMap()
	inputNoise.initialize(width, height, wrapX, wrapY)
	freqMap.initialize(width,    height, wrapX, wrapY)
	twistMap.initialize(width,   height, wrapX, wrapY)
	inputNoise.GenerateNoise()
	inputNoise.Normalize()
	for y in range(freqMap.height):
		for x in range(freqMap.width):
			i = freqMap.GetIndex(x, y)
			#AIAndy Bugfix - Perlin hex evaluation
			if mc.LandmassGenerator == 0:
				freqMap.data[i] = GetPerlinNoise(x,  y, freqMap.width, freqMap.height, varFreq, 1.0, 0.1, 8, inputNoise)
			else:
				xx = x + ((y % 2.0) / 2.0)
				freqMap.data[i] = GetPerlinNoise(xx, y, freqMap.width, freqMap.height, varFreq, 1.0, 0.1, 8, inputNoise)
	freqMap.Normalize()
	for y in range(twistMap.height):
		for x in range(twistMap.width):
			i = twistMap.GetIndex(x, y)
			freq = freqMap.data[i] * (maxFreq - minFreq) + minFreq
			mid = (maxFreq + minFreq) / 2
			coordScale = freq / mid
			offset = (1.0 - coordScale) / mid
			ampChange = 0.85 - (freqMap.data[i] * 0.5)
			#AIAndy Bugfix - Perlin hex evaluation
			if mc.LandmassGenerator == 0:
				twistMap.data[i] = GetPerlinNoise(x  + offset, y + offset, twistMap.width, twistMap.height, mid, 1.0, ampChange, 8, inputNoise)
			else:
				xx = x + ((y % 2.0) / 2.0)
				twistMap.data[i] = GetPerlinNoise(xx + offset, y + offset, twistMap.width, twistMap.height, mid, 1.0, ampChange, 8, inputNoise)
	twistMap.Normalize()
	return twistMap

def GenerateMountainMap(width, height, wrapX, wrapY, initFreq):
	inputNoise1 = FloatMap()
	inputNoise2 = FloatMap()
	mountainMap = FloatMap()
	stdDevMap   = FloatMap()
	noiseMap    = FloatMap()
	moundMap    = FloatMap()
	inputNoise1.initialize(width, height, wrapX, wrapY)
	inputNoise2.initialize(width, height, wrapX, wrapY)
	mountainMap.initialize(width, height, wrapX, wrapY)
	stdDevMap.initialize(width,   height, wrapX, wrapY)
	noiseMap.initialize(width,    height, wrapX, wrapY)
	moundMap.initialize(width,    height, wrapX, wrapY)
	inputNoise1.GenerateBinaryNoise()
	inputNoise1.Normalize()
	inputNoise2.GenerateNoise()
	inputNoise2.Normalize()
	for y in range(mountainMap.height):
		for x in range(mountainMap.width):
			i = mountainMap.GetIndex(x, y)
			#AIAndy Bugfix - Perlin hex evaluation
			if mc.LandmassGenerator == 0:
				mountainMap.data[i] = GetPerlinNoise(x,  y, mountainMap.width, mountainMap.height, initFreq, 1.0, 0.4, 8, inputNoise1)
				noiseMap.data[i]    = GetPerlinNoise(x,  y, mountainMap.width, mountainMap.height, initFreq, 1.0, 0.4, 8, inputNoise2)
			else:
				xx = x + ((y % 2.0) / 2.0)
				mountainMap.data[i] = GetPerlinNoise(xx, y, mountainMap.width, mountainMap.height, initFreq, 1.0, 0.4, 8, inputNoise1)
				noiseMap.data[i]    = GetPerlinNoise(xx, y, mountainMap.width, mountainMap.height, initFreq, 1.0, 0.4, 8, inputNoise2)
			stdDevMap.data[i] = mountainMap.data[i]
	mountainMap.Normalize()
	stdDevMap.Deviate(7)
	stdDevMap.Normalize()
	noiseMap.Normalize()
	for y in range(mountainMap.height):
		for x in range(mountainMap.width):
			i = mountainMap.GetIndex(x, y)
			val = mountainMap.data[i]
			moundMap.data[i] = (math.sin(val * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5) * GetAttenuationFactor(mountainMap, x, y)
			if val < 0.5:
				val = val * 4.0
			else:
				val = (1.0 - val) * 4.0
			mountainMap.data[i] = moundMap.data[i]
	mountainMap.Normalize()
	for y in range(mountainMap.height):
		for x in range(mountainMap.width):
			i = mountainMap.GetIndex(x, y)
			val = mountainMap.data[i]
			mountainMap.data[i] = math.pow(math.pow(math.sin(val * 3.0 * math.pi + math.pi * 0.5), 16) * val, 0.5)
			if mountainMap.data[i] > 0.2:
				mountainMap.data[i] = 1.0
			else:
				mountainMap.data[i] = 0.0
	land = mc.landPercent
	if mc.SeaLevel == 1:
		land *= mc.SeaLevelFactor1
	elif mc.SeaLevel == 2:
		land *= mc.SeaLevelFactor2
	elif mc.SeaLevel == 3:
		land *= mc.SeaLevelFactor3
	elif mc.SeaLevel == 4:
		land *= mc.SeaLevelFactor4
	stdDevThreshold = FindThresholdFromPercent(stdDevMap.data, stdDevMap.length, land, True)
	for y in range(mountainMap.height):
		for x in range(mountainMap.width):
			i = mountainMap.GetIndex(x, y)
			val = mountainMap.data[i]
			dev = 2.0 * stdDevMap.data[i] - 2.0 * stdDevThreshold
			mountainMap.data[i] = (val + moundMap.data[i]) * dev
	mountainMap.Normalize()
	return mountainMap

def GetAttenuationFactor(map, x, y):
	southY     = map.height * mc.southAttenuationRange
	southRange = map.height * mc.southAttenuationRange
	yAttenuation = 1.0
	if y < southY:
		yAttenuation = mc.southAttenuationFactor + (y / southRange) * (1.0 - mc.southAttenuationFactor)
	northY     = map.height - (map.height * mc.northAttenuationRange)
	northRange = map.height * mc.northAttenuationRange
	if y > northY:
		yAttenuation = mc.northAttenuationFactor + ((map.height - y) / northRange) * (1.0 - mc.northAttenuationFactor)
	eastY     = map.width - (map.width * mc.eastAttenuationRange)
	eastRange = map.width * mc.eastAttenuationRange
	xAttenuation = 1.0
	if x > eastY:
		xAttenuation = mc.eastAttenuationFactor + ((map.width - x) / eastRange) * (1.0 - mc.eastAttenuationFactor)
	westY     = map.width * mc.westAttenuationRange
	westRange = map.width * mc.westAttenuationRange
	if x < westY:
		xAttenuation = mc.westAttenuationFactor + (x / westRange) * (1.0 - mc.westAttenuationFactor)
	return yAttenuation * xAttenuation

##############################################################################
## PWS Landmass Generator
##############################################################################

class ElevationMapS(FloatMap):
	def __init__(self):
		return
	
	def GenerateElevationMap(self):
		# create continent areas
		print "Creating Continents"
		# init continentID map
		continentID = FloatMap()
		continentID.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		for y in range(continentID.height):
			for x in range(continentID.width):
				i = continentID.GetIndex(x, y)
				continentID.data[i] = mc.contN + 1
		# seed the initial start points for continents
		seedList = list()
		gridFactor = 1
		for i in range(mc.contN):
			# continent ID list: (ID,x_seed,y_seed,growthFactor,plateDensity)
			dens = mc.contMinDens + (1-mc.contMinDens)*random()
			seedList.append((i,int(random()*continentID.width/gridFactor),int(random()*continentID.height/gridFactor),random(),dens)) # /gridFactor introduced to ensure spacing
		seedList = list(set(seedList)) # remove any (rare) duplicates, reduces number of continents
		# introduce seed sources
		for i in range(len(seedList)):
			seedList[i] = (i,seedList[i][1]*gridFactor,seedList[i][2]*gridFactor,seedList[i][3],seedList[i][4]) #
			ii = continentID.GetIndex(seedList[i][1],seedList[i][2])
			continentID.data[ii] = seedList[i][0] # source
		# grow seeds into areas
		counter = -1
		while sum([x == mc.contN + 1 for x in continentID.data])>0: # while any undefined grid tiles
			counter += 1
			# print counter,sum([x == mc.contN + 1 for x in continentID.data])
			for k in range(len(seedList)): # iterate through continents and grow the boundary by "1"
				ilist = range(continentID.length)
				while len(ilist)>0:
					i = ilist[0]
					del ilist[0]
					x,y = continentID.GetXYFromIndex(i)
					if continentID.data[i] == seedList[k][0]:
						# print q,k,x,y,continentID.data[i],seedList[k]
						for dir in range(1,9):
							xx,yy = GetNeighbor(x,y,dir)
							ii = continentID.GetIndex(xx,yy)
							if ii >= 0 and continentID.data[ii] > mc.contN and random() <= seedList[k][3]:#*(1-0.293*int((dir-1)/4))*1.02**counter: # lower chance on diagonals, higher chance as counter climbs
								continentID.data[ii] = seedList[k][0]
								idx = [ n for n in range(len(ilist)) if ilist[n] == ii]
								if len(idx)>0:
									del ilist[idx[0]]

		#twist em up a bit
		continentID.twistMap(mc.contTwistAngle)

		# smooth boundaries using mode of neighbours
		for i in range(continentID.length):
			x,y = continentID.GetXYFromIndex(i)
			neighbourList = list()
			for dir in range(1,9):
				xx,yy = GetNeighbor(x,y,dir)
				ii = continentID.GetIndex(xx,yy)
				if ii >= 0:
					neighbourList.append(continentID.data[ii])
			#mode = max(set(neighbourList), key=neighbourList.count)
			mode = listMode(neighbourList)
			continentID.data[i] = mode
		# merge surrounded continents
		for seed in seedList:
			neighbourList = list()
			for y in range(continentID.height):
				for x in range(continentID.width):
					i = continentID.GetIndex(x,y)
					if continentID.data[i] == seed[0]:
						for dir in range(1,5):
							xx,yy = GetNeighbor(x,y,dir)
							ii = continentID.GetIndex(xx,yy)
							if ii >= 0 and continentID.data[ii] != seed[0]:
								neighbourList.append(continentID.data[ii])
			neighbourList = list(set(neighbourList))
			if len(neighbourList)<2:
				for y in range(continentID.height):
					for x in range(continentID.width):
						i = continentID.GetIndex(x,y)
						if continentID.data[i] == seed[0]:
							continentID.data[i] = neighbourList[0]
		# update seedList with continent sizes, centroids, mass, and inertia
		for k in range(len(seedList)):
			n = continentID.data.count(seedList[k][0])
			if n == 0:
				seedList[k] = seedList[k] + (0,0,0,0,0,)
			else:
				xCent = seedList[k][1]
				nx = 0
				yCent = seedList[k][2]
				ny = 0
				for y in range(continentID.height):
					for x in range(continentID.width):
						i = continentID.GetIndex(x,y)
						if continentID.data[i] == seedList[k][0]:
							xx = x
							yy = y
							if continentID.wrapX:
								if xCent - x > continentID.width/2:
									xx += continentID.width
								elif x - xCent > continentID.width/2:
									xx -= continentID.width
							if continentID.wrapY:
								if yCent - y > continentID.height/2:
									yy += continentID.height
								elif y - yCent > continentID.height/2:
									yy -= continentID.height
							nx += 1.0
							ny += 1.0
							xCent = xCent*(nx-1)/nx + float(xx)/float(nx)
							yCent = yCent*(ny-1)/ny + float(yy)/float(ny)
				if continentID.wrapX:
					xCent = xCent%continentID.width
				if continentID.wrapY:
					yCent = yCent%continentID.height
				J = 0.0
				for y in range(continentID.height):
					for x in range(continentID.width):
						i = continentID.GetIndex(x,y)
						if continentID.data[i] == seedList[k][0]:
							dx = x - xCent
							if continentID.wrapX:
								if dx > continentID.width/2.0:
									dx = x - (xCent + continentID.width)
								elif dx < -continentID.width/2.0:
									dx = x - (xCent - continentID.width)
							dy = y - yCent
							if continentID.wrapY:
								if dy > continentID.height/2.0:
									dy = y - (yCent + continentID.height)
								elif dy < -continentID.height/2.0:
									dy = y - (yCent - continentID.height)
							r = math.sqrt(dx**2+dy**2)
							J += seedList[k][4]*r**2
				if J==0:
					J=n*seedList[k][4]
				# continent ID list: (ID,x_seed,y_seed,growthFactor,plateDensity,size,x_centroid,y_centroid,m,J)
				seedList[k] = seedList[k] + (n,xCent,yCent,n*seedList[k][4],J)
		# seedList = [seed for seed in seedList if seed[5] > 0]
		# print seedList

		# plate velocities: based on hotspots and plate mass
		print "Plate Tectonics"
		continentU = FloatMap()
		continentV = FloatMap()
		continentU.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		continentV.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		for i in range(continentU.length):
			continentU.data[i] = 0.0
			continentV.data[i] = 0.0
		# hot spot plumes:
		plumeList = list()
		for i in range(mc.contPlumeN):
			# plume ID list: (ID,x,y)
			plumeList.append((i,int(random()*continentID.width),int(random()*continentID.height)))
		plumeList = list(set(plumeList)) # remove any (rare) duplicates, reduces number of plumes
		for i in range(len(plumeList)):
			plumeList[i] = (i,plumeList[i][1],plumeList[i][2])
		# forces on plates due to plumes, convert to velocities of plates
		U = [0]*len(seedList)
		V = [0]*len(seedList)
		R = [0]*len(seedList)
		for y in range(continentU.height):
			for x in range(continentU.width):
				i = continentU.GetIndex(x,y)
				for plume in plumeList:
					dx = x - plume[1]
					if continentU.wrapX:
						if dx > continentU.width/2.0:
							dx = x - (plume[1] + continentU.width)
						elif dx < -continentU.width/2.0:
							dx = x - (plume[1] - continentU.width)
					dy = y - plume[2]
					if continentU.wrapY:
						if dy > continentU.height/2.0:
							dy = y - (plume[2] + continentU.height)
						elif dy < -continentU.height/2.0:
							dy = y - (plume[2] - continentU.height)
					r = math.sqrt(dx**2+dy**2)
					if r != 0:
						F = 1/r
						ang = math.atan2(dy,dx)
						Fx = F*math.cos(ang)
						Fy = F*math.sin(ang)
						id = continentID.data[i]
						U[id] += Fx/seedList[id][8]
						V[id] += Fy/seedList[id][8]
						xCent = seedList[id][6]
						yCent = seedList[id][7]
						dx = x - xCent
						if continentU.wrapX:
							if dx > continentU.width/2.0:
								dx = x - (xCent + continentU.width)
							elif dx < -continentU.width/2.0:
								dx = x - (xCent - continentU.width)
						dy = y - yCent
						if continentU.wrapY:
							if dy > continentU.height/2.0:
								dy = y - (yCent + continentU.height)
							elif dy < -continentU.height/2.0:
								dy = y - (yCent - continentU.height)
						R[id] += (dx*Fy-dy*Fx)/seedList[id][9]
		# apply 
		# print U,V,R
		for y in range(continentU.height):
			for x in range(continentU.width):
				i = continentU.GetIndex(x,y)
				id = continentID.data[i]
				xCent = seedList[id][6]
				yCent = seedList[id][7]
				dx = x - xCent
				if continentU.wrapX:
					if dx > continentU.width/2.0:
						dx = x - (xCent + continentU.width)
					elif dx < -continentU.width/2.0:
						dx = x - (xCent - continentU.width)
				dy = y - yCent
				if continentU.wrapY:
					if dy > continentU.height/2.0:
						dy = y - (yCent + continentU.height)
					elif dy < -continentU.height/2.0:
						dy = y - (yCent - continentU.height)
				continentU.data[i] = U[id] - R[id]*dy
				continentV.data[i] = V[id] + R[id]*dx

		# plate heights:
		print "Creating Elevation Map"
		elevationMap = FloatMap()
		elevationVelMap = FloatMap()
		elevationBouyMap = FloatMap()
		self.elevationBoundaryMap = FloatMap()
		elevationMap.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		elevationVelMap.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		elevationBouyMap.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		self.elevationBoundaryMap.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		for i in range(continentU.length):
			id = continentID.data[i]
			elevationMap.data[i] = 1.0 - seedList[id][4] # initial height based on plate density
			elevationVelMap.data[i] = 0.0
			elevationBouyMap.data[i] = 0.0
			self.elevationBoundaryMap.data[i] = 0.0
		elevationMap.Normalize()
		# gradient due to velocity
		for y in range(continentID.height):
			for x in range(continentID.width):
				i = elevationMap.GetIndex(x,y)
				id = continentID.data[i]
				# add in x dir
				valid = True
				if continentU.data[i] > 0:
					dir = mc.E
				elif continentU.data[i] < 0:
					dir = mc.W
				else:
					dir = 0
					valid = False
				if valid:
					[xx,yy] = GetNeighbor(x,y,dir)
					ii = elevationMap.GetIndex(xx,yy)
					while ii >= 0 and continentID.data[ii]==id:
						elevationVelMap.data[ii] += abs(continentU.data[i])
						[xx,yy] = GetNeighbor(xx,yy,dir)
						ii = elevationMap.GetIndex(xx,yy)
				# add in y dir
				valid = True
				if continentV.data[i] > 0:
					dir = mc.N
				elif continentV.data[i] < 0:
					dir = mc.S
				else:
					dir = 0
					valid = False
				if valid:
					[xx,yy] = GetNeighbor(x,y,dir)
					ii = elevationMap.GetIndex(xx,yy)
					while ii >= 0 and continentID.data[ii]==id:
						elevationVelMap.data[ii] += abs(continentV.data[i])
						[xx,yy] = GetNeighbor(xx,yy,dir)
						ii = elevationMap.GetIndex(xx,yy)
		elevationVelMap.Normalize()
		# bouyancy near centroid, find minimum radial distance from boundary to centroid
		maxr = [1]*len(seedList)
		for y in range(elevationMap.height):
			for x in range(elevationMap.width):
				i = elevationMap.GetIndex(x,y)
				id = continentID.data[i]
				rdir = elevationMap.length
				for dir in range(1,5):
					ii = i
					xx = x
					yy = y
					r = -1
					while ii >= 0 and continentID.data[ii] == id:
						r += 1
						xx,yy = GetNeighbor(xx,yy,dir)
						ii = elevationMap.GetIndex(xx,yy)
					rdir = min(rdir,r)
				elevationBouyMap.data[i] = rdir
				maxr[id] = max(maxr[id],rdir)
		# print maxr
		for i in range(elevationMap.length):
			id = continentID.data[i]
			elevationBouyMap.data[i] = max(0,1 - (elevationBouyMap.data[i]/float(maxr[id]) - 1)**2)
		elevationBouyMap.Normalize()
		# boundary clashes
		for y in range(elevationMap.height):
			for x in range(elevationMap.width):
				i = elevationMap.GetIndex(x,y)
				id = continentID.data[i]
				# check north boundary:
				spread = 3.0
				xx,yy = GetNeighbor(x,y,mc.N)
				ii = elevationMap.GetIndex(xx,yy)
				if ii>=0 and continentID.data[ii] != id:
					crush = max(0,continentV.data[i] - continentV.data[ii])
					slide = abs(continentU.data[i] - continentU.data[ii])
					h = (crush + mc.contSlideFactor*slide) * (0.5 + random())
					self.AddMountain(x,y + int(spread*random()-spread/2.0),h*(random()+0.5),max(1,int(mc.contBoundaryRadius*random())))
					self.AddMountain(x,y,(crush + mc.contSlideFactor*slide)*mc.contBoundaryLift,mc.contBoundaryLiftRadius) # continental shelf lift
				# check south boundary:
				xx,yy = GetNeighbor(x,y,mc.S)
				ii = elevationMap.GetIndex(xx,yy)
				if ii>=0 and continentID.data[ii] != id:
					crush = max(0,continentV.data[ii] - continentV.data[i])
					slide = abs(continentU.data[i] - continentU.data[ii])
					h = (crush + mc.contSlideFactor*slide) * (0.5 + random())
					self.AddMountain(x,y + int(spread*random()-spread/2.0),h*(random()+0.5),max(1,int(mc.contBoundaryRadius*random())))
					self.AddMountain(x,y,(crush + mc.contSlideFactor*slide)*mc.contBoundaryLift,mc.contBoundaryLiftRadius) # continental shelf lift
				# check east boundary:
				xx,yy = GetNeighbor(x,y,mc.E)
				ii = elevationMap.GetIndex(xx,yy)
				if ii>=0 and continentID.data[ii] != id:
					crush = max(0,continentU.data[i] - continentU.data[ii])
					slide = abs(continentV.data[i] - continentV.data[ii])
					h = (crush + mc.contSlideFactor*slide) * (0.5 + random())
					self.AddMountain(x + int(spread*random()-spread/2.0),y,h*(random()+0.5),max(1,int(mc.contBoundaryRadius*random())))
					self.AddMountain(x,y,(crush + mc.contSlideFactor*slide)*mc.contBoundaryLift,mc.contBoundaryLiftRadius) # continental shelf lift
				# check west boundary:
				xx,yy = GetNeighbor(x,y,mc.W)
				ii = elevationMap.GetIndex(xx,yy)
				if ii>=0 and continentID.data[ii] != id:
					crush = max(0,continentU.data[ii] - continentU.data[i])
					slide = abs(continentV.data[i] - continentV.data[ii])
					h = (crush + mc.contSlideFactor*slide) * (0.5 + random())
					self.AddMountain(x + int(spread*random()-spread/2.0),y,h*(random()+0.5),max(1,int(mc.contBoundaryRadius*random())))
					self.AddMountain(x,y,(crush + mc.contSlideFactor*slide)*mc.contBoundaryLift,mc.contBoundaryLiftRadius) # continental shelf lift
		self.elevationBoundaryMap.Normalize()
		# hot spot volcanic activity (including plate drift over hot spot)
		for plume in plumeList:
			x = plume[1]
			y = plume[2]
			i = elevationMap.GetIndex(x,y)
			id = continentID.data[i]
			for j in range(0,mc.contHotSpotDecay):
				if continentID.data[i] != id:
					break
				h = (1-math.exp(j-mc.contHotSpotDecay))*mc.contHotSpotFactor
				self.AddMountain(x,y,h,max(1,int(mc.contHotSpotRadius*random())))
				u = continentU.data[i]
				v = continentV.data[i]
				ang = math.atan2(v,u)
				x += int(mc.contHotSpotPeriod*math.cos(ang)*random())
				if elevationMap.wrapX:
					x = x%elevationMap.width
				else:
					if x<0 or x>=elevationMap.width:
						break
				y += int(mc.contHotSpotPeriod*math.sin(ang)*random())
				if elevationMap.wrapY:
					y = y%elevationMap.height
				else:
					if y<0 or y>=elevationMap.height:
						break
				i = elevationMap.GetIndex(x,y)
		
		# add all together
		for i in range(continentU.length):
			elevationMap.data[i] = mc.contDensFactor*elevationMap.data[i] + mc.contVelFactor*elevationVelMap.data[i]
		elevationMap.Smooth(mc.contBoundarySmooth)
		for i in range(continentU.length):
			elevationMap.data[i] = elevationMap.data[i] + mc.contBouyHeightFactor*elevationBouyMap.data[i] + mc.contBoundaryFactor*self.elevationBoundaryMap.data[i]
		elevationMap.Normalize()

		# add some pepper, perlin noise:
		elevationPerlinMap = FloatMap()
		inputNoise = FloatMap()
		elevationPerlinMap.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		inputNoise.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		for i in range(elevationPerlinMap.length):
			elevationPerlinMap.data[i] = 0.0
		inputNoise.GenerateNoise()
		inputNoise.Normalize()
		for y in range(elevationPerlinMap.height):
			for x in range(elevationPerlinMap.width):
				i = elevationPerlinMap.GetIndex(x,y)
				elevationPerlinMap.data[i] = GetPerlinNoise(x,  y, elevationPerlinMap.width, elevationPerlinMap.height, 0.08, 1.0, 0.5, 12, inputNoise)
		elevationPerlinMap.Normalize()

		for i in range(continentU.length):
			elevationMap.data[i] = elevationMap.data[i] + mc.contPerlinFactor*elevationPerlinMap.data[i]
		elevationMap.Normalize()

		# Sea Level
		land = mc.landPercent
		if mc.SeaLevel == 1:
			land *= mc.SeaLevelFactor1
		elif mc.SeaLevel == 2:
			land *= mc.SeaLevelFactor2
		elif mc.SeaLevel == 3:
			land *= mc.SeaLevelFactor3
		elif mc.SeaLevel == 4:
			land *= mc.SeaLevelFactor4
		self.seaLevelThreshold = FindValueFromPercent(elevationMap.data, elevationMap.length, land, True)
		waterTiles  = []
		waterLength = 0
		for y in range(elevationMap.height):
			for x in range(elevationMap.width):
				i = elevationMap.GetIndex(x, y)
				if elevationMap.data[i] < self.seaLevelThreshold:
					waterTiles.append(elevationMap.data[i])
					waterLength += 1
		self.coastLevelThreshold = FindValueFromPercent(waterTiles, waterLength, mc.coastPercent, True)
		
		for i in range(self.length):
			self.data[i] = elevationMap.data[i]

	def AddMountain(self,x,y,h,r):
		for xx in range(-r,r+1):
			for yy in range(-r,r+1):
				radius = math.sqrt(xx**2+yy**2)
				if radius <= r:
					i = self.elevationBoundaryMap.GetIndex(x+xx,y+yy)
					if i>= 0:
						self.elevationBoundaryMap.data[i] += max(0,h*(math.cos(math.pi*radius/r)+1.0)/2.0)


	def IsBelowSeaLevel(self, x, y):
		i = self.GetIndex(x, y)
		if self.data[i] < self.seaLevelThreshold:
			return True
		return False


	def IsBelowCoastLevel(self, x, y):
		i = self.GetIndex(x, y)
		if self.data[i] < self.coastLevelThreshold:
			return True
		return False


	def GetAltitudeAboveSeaLevel(self, x, y):
		i = self.GetIndex(x, y)
		if i == -1:
			return 0.0
		altitude = self.data[i]
		if altitude <= self.seaLevelThreshold:
			return 0.0
		altitude = (altitude - self.seaLevelThreshold) / (1.0 - self.seaLevelThreshold)
		return altitude


	def FillInLakes(self):
		am = AreaMap(self.width, self.height, True, True)
		am.defineAreas(self.IsBelowSeaLevel)
		oceanID = am.getOceanID()
		for y in range(self.height):
			for x in range(self.width):
				if self.IsBelowSeaLevel(x, y):
					i = self.GetIndex(x, y)
					if am.data[i] != oceanID:
						#check the size of this body of water, if too small, change to land
						for a in am.areaList:
							if a.ID == am.data[i] and a.size < mc.minOceanSize:
								self.data[i] = self.seaLevelThreshold

eS = ElevationMapS()

##############################################################################
## PW3 Landmass Generator
##############################################################################

class ElevationMap3(FloatMap):
	def __init__(self):
		return


	def GenerateElevationMap(self):
		print "Generating Elevation Map"
		# force "new world" by splitting map into 2 parts
		# offset, angled plane intersecting a cylinder
		radius = self.width / 2.0 / math.pi
		ang_max = math.degrees(math.atan( self.height / 2.0 / radius ))
		ang1 = PRand.randint( 0, 90 )
		splitMap = FloatMap()
		splitMap.initialize(self.width, self.height, mc.WrapX, mc.WrapY)
		if ang1 >= ang_max:
			# plane intersects from above
			off_add = 0
			min_frac = self.height / math.tan(math.radians(ang1)) / radius / 4.0
			if min_frac < mc.minSizeNewWorldFrac:
				frac_add = mc.minSizeNewWorldFrac - min_frac
				off_add = frac_add * radius
			off_max = radius - self.height / 2.0 / math.tan(math.radians(ang1)) - off_add
			off1 = PRand.randint(-int(off_max),int(off_max))
			twinsplit = True
			splity1 = range(self.height)
			splity2 = range(self.height)
			splitx1 = range(self.height)
			splitx2 = range(self.height)
			# add in 2 random waves EACH SIDE @ 2x and 3x frequencies
			rand_wav11 = PRand.random() * self.width / 10.0
			rand_wav12 = PRand.random() * self.width / 10.0
			rand_wav21 = PRand.random() * self.width / 20.0
			rand_wav22 = PRand.random() * self.width / 20.0
			rand_phase11 = PRand.random() * 2.0 * math.pi
			rand_phase12 = PRand.random() * 2.0 * math.pi
			rand_phase21 = PRand.random() * 2.0 * math.pi
			rand_phase22 = PRand.random() * 2.0 * math.pi
			for y in range(self.height):
				splitx1[y] = max(0, min( self.width, math.acos( ( (y - self.height / 2.0) / math.tan(math.radians(ang1)) + off1 ) / radius ) * radius + rand_wav11 * math.cos( 2.0 * 2.0 * math.pi * y / self.height + rand_phase11 ) + rand_wav21 * math.cos( 3.0 * 2.0 * math.pi * y / self.height + rand_phase11 ) + PRand.random() * self.width / 30.0))
				splitx2[y] = max( splitx1[y] + 1, min( self.width, self.width - math.acos( ( (y - self.height / 2.0) / math.tan(math.radians(ang1)) + off1 ) / radius ) * radius + rand_wav12 * math.cos( 2.0 * 2.0 * math.pi * y / self.height + rand_phase12 ) + rand_wav22 * math.cos( 3.0 * 2.0 * math.pi * y / self.height + rand_phase12 ) + PRand.random() * self.width / 30.0))
				# create attenuation maps with dead zones
				for x in range(self.width):
					if not (abs(x - splitx1[y]) <= mc.splitWidth or abs(x - splitx2[y]) <= mc.splitWidth ):
						i = self.GetIndex(x, y)
						if x > splitx1[y] and x < splitx2[y]:
							centroid = (splitx1[y] + splitx2[y])/2.0
							if x <= centroid:
								splitMap.data[i] = 1.0 - math.exp( -mc.splitAttenuationFactor*(x - splitx1[y] - mc.splitWidth))
							else:
								splitMap.data[i] = 1.0 - math.exp( -mc.splitAttenuationFactor*(splitx2[y] - x - mc.splitWidth))
						else:
							splitx2n = 1.0*splitx2[y] - 1.0*self.width
							if x > splitx1[y]:
								xn = 1.0*x - 1.0*self.width
							else:
								xn = 1.0*x
							centroid = (splitx1[y] + splitx2n)/2.0
							if xn >= centroid:
								splitMap.data[i] = 1.0 - math.exp( -mc.splitAttenuationFactor*(splitx1[y] - xn - mc.splitWidth))
								# xout = splitx1[y] - xn - mc.splitWidth
							else:
								splitMap.data[i] = 1.0 - math.exp( -mc.splitAttenuationFactor*(xn - splitx2n - mc.splitWidth))
								# xout = xn - splitx2n - mc.splitWidth
							# print("centroid",centroid,"x",x,"xn",xn,"xout",xout,"splitx2n",splitx2n,"splitx1",splitx1[y])
		else:
			# plane instersect across
			off_add = 0
			min_frac = radius * math.tan(math.radians(ang1)) / self.height
			if min_frac < mc.minSizeNewWorldFrac:
				frac_add = mc.minSizeNewWorldFrac - min_frac
				off_add = frac_add * self.height / 2.0
			off_max = self.height / 2.0 - radius * math.tan(math.radians(ang1)) - off_add
			off1 = PRand.randint(-int(off_max),int(off_max))
			twinsplit = False
			splity1 = range(self.width)
			splitx1 = range(self.width)
			# add in 2 random waves @ 2x and 3x frequencies
			rand_wav1 = PRand.random() * self.height / 5.0
			rand_wav2 = PRand.random() * self.height / 10.0
			rand_phase1 = PRand.random() * 2.0 * math.pi
			rand_phase2 = PRand.random() * 2.0 * math.pi
			for x in range(self.width):
				splity1[x] = max( 0 , min ( self.height , off1 + math.tan(math.radians(ang1)) * math.cos(x / radius) * radius + self.height / 2.0 + rand_wav1 * math.cos( 2.0 * x / radius + rand_phase1 ) + rand_wav2 * math.cos( 3.0 * x / radius + rand_phase1 ) + PRand.random() * self.height / 20.0))
				for y in range(self.height):
					if not (abs(y - splity1[x]) <= mc.splitWidth ):
						i = self.GetIndex(x, y)
						if y > splity1[x]:
							splitMap.data[i] = 1.0 - math.exp( -mc.splitAttenuationFactor*(y - splity1[x] - mc.splitWidth))
						else:
							splitMap.data[i] = 1.0 - math.exp( -mc.splitAttenuationFactor*(splity1[x] - y - mc.splitWidth))
		splitMap.Smooth(1)
		
		twistMinFreq = 128.0 / self.width * mc.twistMinFreq #0.02  / 128
		twistMaxFreq = 128.0 / self.width * mc.twistMaxFreq #0.12  / 128
		twistVar     = 128.0 / self.width * mc.twistVar     #0.042 / 128
		mountainFreq = 128.0 / self.width * mc.mountainFreq #0.05  / 128
		twistMap     = GenerateTwistedPerlinMap(self.width, self.height, mc.WrapX, mc.WrapY, twistMinFreq, twistMaxFreq, twistVar)
		mountainMap  = GenerateMountainMap(self.width,      self.height, mc.WrapX, mc.WrapY, mountainFreq)
		for y in range(self.height):
			for x in range(self.width):
				i = self.GetIndex(x, y)
				tVal = twistMap.data[i]
				tVal = math.pow(math.sin(tVal * math.pi - math.pi * 0.5) * 0.5 + 0.5, 0.25) #this formula adds a curve flattening the extremes
				self.data[i] = (tVal + ((mountainMap.data[i] * 2.0) - 1.0) * mc.mountainWeight) * splitMap.data[i]
		self.Normalize()
		
		##attenuation should not break normalization
		for y in range(self.height):
			for x in range(self.width):
				i = self.GetIndex(x, y)
				attenuationFactor = GetAttenuationFactor(self, x, y)
				self.data[i] = self.data[i] * attenuationFactor
		
		land = mc.landPercent
		if mc.SeaLevel == 1:
			land *= mc.SeaLevelFactor1
		elif mc.SeaLevel == 2:
			land *= mc.SeaLevelFactor2
		elif mc.SeaLevel == 3:
			land *= mc.SeaLevelFactor3
		elif mc.SeaLevel == 4:
			land *= mc.SeaLevelFactor4
		self.seaLevelThreshold = FindThresholdFromPercent(self.data, self.length, land, True)
		waterTiles  = []
		waterLength = 0
		for y in range(self.height):
			for x in range(self.width):
				i = GetIndex(x, y)
				if self.IsBelowSeaLevel(x, y):
					waterTiles.append(self.data[i])
					waterLength += 1
		self.coastLevelThreshold = FindValueFromPercent(waterTiles, waterLength, mc.coastPercent, True)


	def IsBelowSeaLevel(self, x, y):
		i = self.GetIndex(x, y)
		if self.data[i] < self.seaLevelThreshold:
			return True
		return False


	def IsBelowCoastLevel(self, x, y):
		i = self.GetIndex(x, y)
		if self.data[i] < self.coastLevelThreshold:
			return True
		return False


	def GetAltitudeAboveSeaLevel(self, x, y):
		i = self.GetIndex(x, y)
		if i == -1:
			return 0.0
		altitude = self.data[i]
		if altitude <= self.seaLevelThreshold:
			return 0.0
		altitude = (altitude - self.seaLevelThreshold) / (1.0 - self.seaLevelThreshold)
		return altitude


	def FillInLakes(self):
		am = AreaMap(self.width, self.height, True, True)
		am.defineAreas(self.IsBelowSeaLevel)
		oceanID = am.getOceanID()
		for y in range(self.height):
			for x in range(self.width):
				if self.IsBelowSeaLevel(x, y):
					i = self.GetIndex(x, y)
					if am.data[i] != oceanID:
						#check the size of this body of water, if too small, change to land
						for a in am.areaList:
							if a.ID == am.data[i] and a.size < mc.minOceanSize:
								self.data[i] = self.seaLevelThreshold

e3 = ElevationMap3()

##############################################################################
## PW2 Landmass Generator
##############################################################################

class ElevationMap2(FloatMap):
	def __init__(self):
		return


	def GenerateElevationMap(self):
		self.length = mc.hmWidth * mc.hmHeight
		self.data   = array('d')
		for i in range(self.length):
			self.data.append(0.0)
		self.GenerateMidpointDisplacement()


	def checkMaxGrain(self):
		#hm map dimensions (minus 1 if no wrapping) must be evenly divisible by max grain
		ok = True
		width  = mc.hmWidth
		height = mc.hmHeight
		if not mc.WrapX:
			width  -= 1
		if not mc.WrapY:
			height -= 1
		if width  % mc.hmMaxGrain != 0:
			ok = False
		if height % mc.hmMaxGrain != 0:
			ok = False
		if not ok:
			raise ValueError, "height map dimesions not divisible by mc.hmMaxGrain. also check wrapping options"


	def isPlotOnMargin(self, x, y):
		marginSize = mc.hmMaxGrain * mc.hmGrainMargin
		#first check top and bottom
		if mc.southMargin:
			if y < marginSize:
				return True
		if mc.northMargin:
			if y > mc.hmHeight - marginSize:
				return True
		#check right and left
		if mc.westMargin:
			if x < marginSize:
				return True
		if mc.eastMargin:
			if x > mc.hmWidth - marginSize:
				return True
		#now check middle
		if mc.hmSeparation != mc.NO_SEPARATION:
			if mc.hmSeparation == mc.NORTH_SOUTH_SEPARATION:
				dimension = y
				middle = mc.hmHeight / 2
			elif mc.hmSeparation == mc.EAST_WEST_SEPARATION:
				dimension = x
				middle = mc.hmWidth  / 2
			else:
				raise ValueError, "bad hmSeparation type"
			if dimension > middle - marginSize and dimension < middle + marginSize:
				return True
		return False


	def GenerateMidpointDisplacement(self):
		self.checkMaxGrain()
		#make list of map plots that aren't on margin for each
		#map quadrant. We want to place the initial peaks randomly, but we
		#also want to ensure fairly even distribution so that
		#not all the peaks are on one side of the map. For this purpose
		#we will treat each map quadrant separately.
		peaksNWList = list()
		peaksNEList = list()
		peaksSWList = list()
		peaksSEList = list()
		middleX = mc.hmWidth  / 2
		middleY = mc.hmHeight / 2
		for y in range(0, mc.hmHeight, mc.hmMaxGrain):
			for x in range(0, mc.hmWidth, mc.hmMaxGrain):
				if not self.isPlotOnMargin(x, y):
					if x < middleX and y < middleY:
						peaksSWList.append((x, y))
					elif x >= middleX and y < middleY:
						peaksSEList.append((x, y))
					elif x < middleX and y >= middleY:
						peaksNWList.append((x, y))
					elif x >= middleX and y >= middleY:
						peaksNEList.append((x, y))
		#shuffle the lists
		peaksNWList = ShuffleList(peaksNWList)
		peaksNEList = ShuffleList(peaksNEList)
		peaksSWList = ShuffleList(peaksSWList)
		peaksSEList = ShuffleList(peaksSEList)
		#place desired number of peaks in each quadrant
		totalNonMargin  = len(peaksNWList)
		totalNonMargin += len(peaksNEList)
		totalNonMargin += len(peaksSWList)
		totalNonMargin += len(peaksSEList)
		count = max(1, int(float(totalNonMargin) * mc.hmInitialPeakPercent * 0.25))
		for n in range(count):
			x, y = peaksNWList[n]
			i = GetHmIndex(x, y)
			self.data[i] = 1.0
			x, y = peaksNEList[n]
			i = GetHmIndex(x, y)
			self.data[i] = 1.0
			x, y = peaksSWList[n]
			i = GetHmIndex(x, y)
			self.data[i] = 1.0
			x, y = peaksSEList[n]
			i = GetHmIndex(x, y)
			self.data[i] = 1.0
		#Now use a diamond-square algorithm(sort of) to generate the rest
		currentGrain = float(mc.hmMaxGrain)
		while currentGrain > 1.0:
			#h is scalar for random displacement
			h = (currentGrain/float(mc.hmMaxGrain)) * float(mc.hmNoiseLevel)
			#First do the 'square' pass
			for y in range(0, mc.hmHeight, int(currentGrain)):
				for x in range(0, mc.hmWidth, int(currentGrain)):
					#on the square pass, GetHmIndex should handle all wrapping needs
					topLeft = GetHmIndex(x, y)
					topRight = GetHmIndex(x + int(currentGrain), y)
					if topRight == -1:
						continue #this means no wrap in x direction
					bottomLeft = GetHmIndex(x, y + int(currentGrain))
					if bottomLeft == -1:
						continue #this means no wrap in y direction
					bottomRight = GetHmIndex(x + int(currentGrain),       y + int(currentGrain))
					middle      = GetHmIndex(x + int(currentGrain / 2.0), y + int(currentGrain / 2.0))
					average = (self.data[topLeft] + self.data[topRight] + self.data[bottomLeft] + self.data[bottomRight]) / 4.0
					displacement = h * PRand.random() - h / 2.0
					self.data[middle] = average + displacement
					#now add that heuristic to the four points to diminish
					#artifacts. We don't need this on the diamond pass I don't think
					displacement = h * PRand.random() - h / 2.0
					self.data[topLeft] += displacement
					displacement = h * PRand.random() - h / 2.0
					self.data[topRight] += displacement
					displacement = h * PRand.random() - h / 2.0
					self.data[bottomLeft] += displacement
					displacement = h * PRand.random() - h / 2.0
					self.data[bottomRight] += displacement
			#Now do the 'diamond' pass, there are two diamonds for each x.
			#Possible wrapping is a big complication on this pass. Sorry!
			for y in range(0, mc.hmHeight, int(currentGrain)):
				for x in range(0, mc.hmWidth, int(currentGrain)):
					#first do the right facing diamond
					left = GetHmIndex(x,y)
					right = GetHmIndex(x + int(currentGrain),y)
					if right != -1: #if we're off map at this point go to next diamond
						average = self.data[left] + self.data[right]
						contributers = 2 #each diamond may have two or three contributers, 2 so far
						top = GetHmIndex(x + int(currentGrain / 2.0), y - int(currentGrain / 2.0))
						if top != -1:
							contributers += 1
							average += self.data[top]
						bottom = GetHmIndex(x + int(currentGrain / 2.0), y + int(currentGrain / 2.0))
						if bottom != -1:
							contributers += 1
							average += self.data[bottom]
						average = average/float(contributers)
						middle = GetHmIndex(x + int(currentGrain / 2.0), y)
						displacement = h * PRand.random() - h / 2.0
						self.data[middle] = average + displacement
					#now do the down facing diamond
					top = GetHmIndex(x,y)
					bottom = GetHmIndex(x,y + int(currentGrain))
					if bottom != -1:
						average = self.data[top] + self.data[bottom]
						contributers = 2
						right = GetHmIndex(x + int(currentGrain / 2.0), y + int(currentGrain / 2.0))
						if right != -1:
							contributers += 1
							average += self.data[right]
						left = GetHmIndex(x - int(currentGrain / 2.0), y + int(currentGrain / 2.0))
						if left != -1:
							contributers += 1
							average += self.data[left]
						average = average/float(contributers)
						middle = GetHmIndex(x,y + int(currentGrain / 2.0))
						displacement = h * PRand.random() - h / 2.0
						self.data[middle] = average + displacement
			currentGrain = currentGrain / 2.0
		NormalizeMap(self.data, mc.hmWidth, mc.hmHeight)


	def PerformTectonics(self):
		self.plateMap  = list()
		growthPlotList = list()
		plateList      = list()
		borderMap           = array('i') #this will help in later distance calculations
		self.plateHeightMap = array('d')
		preSmoothMap        = array('d')
		maxDistance = math.sqrt(pow(float(mc.distanceFilterSize / 2), 2) + pow(float(mc.distanceFilterSize / 2), 2))
		#initialize maps
		for y in range(mc.hmHeight):
			for x in range(mc.hmWidth):
				i = GetHmIndex(x, y)
				self.plateMap.append(PlatePlot(0, maxDistance))
				borderMap.append(False)
				self.plateHeightMap.append(0.0)
				preSmoothMap.append(0.0)
		plateList.append(Plate(0, -1, -1)) #zero placeholder (very silly I know)
		#seed plates
		for i in range(1, mc.hmNumberOfPlates + 1):
			#first find a random seed point that is not blocked by previous points
			iterations = 0
			while (True):
				iterations += 1
				if iterations > 10000:
					raise ValueError, "endless loop in region seed placement"
				seedX = PRand.randint(0, mc.hmWidth  + 1)
				seedY = PRand.randint(0, mc.hmHeight + 1)
				n = GetHmIndex(seedX, seedY)
				if not self.isSeedBlocked(plateList, seedX, seedY):
					self.plateMap[n].plateID = i
					plate = Plate(i, seedX, seedY)
					plateList.append(plate)
					#Now fill a 3x3 area to insure a minimum region size
					for direction in range(1, 9):
						xx, yy = GetNeighbor(seedX, seedY, direction)
						nn = GetHmIndex(xx, yy)
						if nn != -1:
							self.plateMap[nn].plateID = i
							plot = (xx, yy, i)
							growthPlotList.append(plot)
					break		
		#Now cause the seeds to grow into plates
		iterations = 0
		while(len(growthPlotList) > 0):
			iterations += 1
			if iterations > 200000:
				raise ValueError, "endless loop in plate growth"
			plot = growthPlotList[0]
			roomLeft = False
			for direction in range(1, 5):
				x, y, plateID = plot
				i = GetHmIndex(x, y)
				xx, yy = GetNeighbor(x, y, direction)
				ii = GetHmIndex(xx, yy)
				if ii == -1:
					plateList[plateID].isOnMapEdge = True
					continue
				if self.plateMap[ii].plateID != plateID and self.plateMap[ii].plateID != 0:
					borderMap[i]  = True
					borderMap[ii] = True
				elif self.plateMap[ii].plateID == 0:
					roomLeft = True
					if direction == mc.N or direction == mc.S:
						growthChance = mc.plateGrowthChanceY
					else:
						growthChance = mc.plateGrowthChanceX
					if PRand.random() < growthChance:
						self.plateMap[ii].plateID = plateID
						newPlot = (xx, yy, plateID)
						growthPlotList.append(newPlot)
			#move plot to the end of the list if room left, otherwise
			#delete it if no room left
			if roomLeft:
				growthPlotList.append(plot)
			del growthPlotList[0]
		#to balance the map we want at least one plate stagger upward
		#in each quadrant
		NWfound = False
		NEfound = False
		SEfound = False
		SWfound = False
		for plate in plateList:
			if plate.GetQuadrant() == plate.NW and not NWfound:
				plate.raiseOnly = True
				NWfound         = True
			if plate.GetQuadrant() == plate.NE and not NEfound:
				plate.raiseOnly = True
				NEfound         = True
			if plate.GetQuadrant() == plate.SE and not SEfound:
				plate.raiseOnly = True
				SEfound         = True
			if plate.GetQuadrant() == plate.SW and not SWfound:
				plate.raiseOnly = True
				SWfound         = True
		#Stagger the plates somewhat to add interest
		steps = int(mc.plateStaggerRange / mc.plateStagger)
		for i in range(self.length):
			if plateList[self.plateMap[i].plateID].isOnMapEdge and PRand.random() < mc.chanceForWaterEdgePlate:
				preSmoothMap[i] = 0.0
			elif plateList[self.plateMap[i].plateID].raiseOnly:
				preSmoothMap[i] = (float(self.plateMap[i].plateID % steps) * mc.plateStagger) / 2.0 + 0.5			   
			else:
				preSmoothMap[i] = float(self.plateMap[i].plateID % steps) * mc.plateStagger
		#Now smooth the plate height map and create the distance map at the same time
		#Since the algorithm is the same
		for y in range(mc.hmHeight):
			for x in range(mc.hmWidth):
				contributers = 0
				avg = 0
				i = GetHmIndex(x, y)
				isBorder = False
				if borderMap[i]:
					isBorder = True
				plateID = self.plateMap[i].plateID
				for yy in range(y - mc.distanceFilterSize / 2, y + mc.distanceFilterSize / 2 + 1, 1):
					for xx in range(x - mc.distanceFilterSize / 2, x + mc.distanceFilterSize / 2 + 1, 1):
						ii = GetHmIndex(xx, yy)
						if ii == -1:
							continue
						contributers += 1
						avg += preSmoothMap[ii]
						if isBorder and plateID != self.plateMap[ii].plateID:
							distance = math.sqrt(pow(float(y - yy), 2) + pow(float(x - xx), 2))
							if distance < self.plateMap[ii].distanceList[plateID]:
								self.plateMap[ii].distanceList[plateID] = distance
				avg = avg/float(contributers)
				self.plateHeightMap[i] = avg
		#Now add ripple formula to plateHeightMap
		for i in range(self.length):
			avgRippleTop    = 0.0
			avgRippleBottom = 0.0
			for plateID in range(1, mc.hmNumberOfPlates + 1):
				distanceWeight = maxDistance - self.plateMap[i].distanceList[plateID]
				if plateList[plateID].seedX < plateList[self.plateMap[i].plateID].seedX:
					angleDifference = AngleDifference(plateList[self.plateMap[i].plateID].angle, plateList[plateID].angle)
				else:
					angleDifference = AngleDifference(plateList[plateID].angle, plateList[self.plateMap[i].plateID].angle)
				ripple = (pow(math.cos(mc.rippleFrequency * self.plateMap[i].distanceList[plateID]) * (-self.plateMap[i].distanceList[plateID] / maxDistance + 1), 2) + (-self.plateMap[i].distanceList[plateID] / maxDistance + 1)) * mc.rippleAmplitude * math.sin(math.radians(angleDifference))
				avgRippleTop += (ripple * distanceWeight)
				avgRippleBottom += distanceWeight
			if avgRippleBottom == 0.0:
				avgRipple = 0.0
			else:
				avgRipple = avgRippleTop / avgRippleBottom
			self.plateHeightMap[i] += avgRipple - (avgRipple * PRand.random() * mc.plateNoiseFactor)
		NormalizeMap(self.plateHeightMap, mc.hmWidth, mc.hmHeight)


	def CombineMaps(self):
		#Now add plateHeightMap to HeightMap
		for i in range(self.length):
			self.data[i] += self.plateHeightMap[i] * mc.plateMapScale
		#depress margins, this time with brute force
		marginSize = mc.hmMaxGrain * mc.hmGrainMargin
		for y in range(mc.hmHeight):
			for x in range(mc.hmWidth):
				i = GetHmIndex(x, y)
				if mc.westMargin:
					if x < marginSize:
						self.data[i] *= (float(x)/float(marginSize)) * (1.0 - mc.hmMarginDepth) + mc.hmMarginDepth
				if mc.eastMargin:
					if mc.hmWidth - x < marginSize:
						self.data[i] *= (float(mc.hmWidth - x) / float(marginSize)) * (1.0 - mc.hmMarginDepth) + mc.hmMarginDepth
				if mc.southMargin:
					if y < marginSize:
						self.data[i] *= (float(y) / float(marginSize)) * (1.0 - mc.hmMarginDepth) + mc.hmMarginDepth
				if mc.northMargin:
					if mc.hmHeight - y < marginSize:
						self.data[i] *= (float(mc.hmHeight - y) / float(marginSize)) * (1.0 - mc.hmMarginDepth) + mc.hmMarginDepth
				if mc.hmSeparation == mc.NORTH_SOUTH_SEPARATION:
					difference = abs((mc.hmHeight / 2) - y)
					if difference < marginSize:
						self.data[i] *= (float(difference) / float(marginSize)) * (1.0 - mc.hmMarginDepth) + mc.hmMarginDepth
				elif mc.hmSeparation == mc.EAST_WEST_SEPARATION:
					difference = abs((mc.hmWidth / 2) - x)
					if difference < marginSize:
						self.data[i] *= (float(difference) / float(marginSize)) * (1.0 - mc.hmMarginDepth) + mc.hmMarginDepth
		NormalizeMap(self.data, mc.hmWidth, mc.hmHeight)


	def AddWaterBands(self):
		#validate water bands. Maps that wrap cannot have one in that direction
		if mc.WrapX and (mc.eastWaterBand  != 0 or mc.westWaterBand  != 0):
			raise ValueError,"east/west water bands cannot be used when wrapping in X direction."
		if mc.WrapY and (mc.northWaterBand != 0 or mc.southWaterBand != 0):
			raise ValueError,"north/south water bands cannot be used when wrapping in Y direction."
		newWidth  = mc.hmWidth  + mc.eastWaterBand  + mc.westWaterBand
		newHeight = mc.hmHeight + mc.northWaterBand + mc.southWaterBand
		newHeightMap = array('d')
		for y in range(newHeight):
			for x in range(newWidth):
				ii = GetHmIndex(x - mc.westWaterBand, y - mc.southWaterBand)
				if ii >= 0:
					newHeightMap.append(self.data[ii])
				else:
					newHeightMap.append(0.0)
		mc.hmWidth  = newWidth
		mc.hmHeight = newHeight
		self.data = newHeightMap


	def CalculateSeaLevel(self):
		land = mc.landPercent
		if mc.SeaLevel == 1:
			land *= mc.SeaLevelFactor1
		elif mc.SeaLevel == 2:
			land *= mc.SeaLevelFactor2
		elif mc.SeaLevel == 3:
			land *= mc.SeaLevelFactor3
		elif mc.SeaLevel == 4:
			land *= mc.SeaLevelFactor4
		seaLevel = FindValueFromPercent(self.data, self.length, land, True)
		self.seaLevelThreshold = seaLevel
		waterTiles  = []
		waterLength = 0
		for y in range(self.height):
			for x in range(self.width):
				i = GetIndex(x, y)
				if self.data[i] < seaLevel:
					waterTiles.append(self.data[i])
					waterLength += 1
		self.coastLevelThreshold = FindValueFromPercent(waterTiles, waterLength, mc.coastPercent, True)


	def IsBelowSeaLevel(self, x, y):
		i = GetHmIndex(x, y)
		if self.data[i] < self.seaLevelThreshold:
			return True
		return False
		
	def IsBelowCoastLevel(self, x, y):
		i = GetHmIndex(x, y)
		if self.data[i] < self.coastLevelThreshold:
			return True
		return False


	## This function returns altitude in relation to sea level with
	## 0.0 being seaLevel and 1.0 being highest altitude
	def GetAltitudeAboveSeaLevel(self, x, y):
		i = GetHmIndex(x, y)
		if i == -1:
			return 0.0
		altitude = self.data[i]
		if altitude <= self.seaLevelThreshold:
			return 0.0
		altitude = (altitude - self.seaLevelThreshold) / (1.0 - self.seaLevelThreshold)
		return altitude


	def setAltitudeAboveSeaLevel(self, x, y, altitude):
		i = GetHmIndex(x, y)
		if i == -1:
			return
		self.data[i] = ((1.0 - self.seaLevelThreshold) * altitude) + self.seaLevelThreshold


	def isSeedBlocked(self, plateList, seedX, seedY):
		for plate in plateList:
			if seedX > plate.seedX - mc.minSeedRange and seedX < plate.seedX + mc.minSeedRange:
				if seedY > plate.seedY - mc.minSeedRange and seedY < plate.seedY + mc.minSeedRange:
					return True
		#Check for edge
		if seedX < mc.minEdgeRange or seedX >= (mc.hmWidth  + 1) - mc.minEdgeRange:
			return True
		if seedY < mc.minEdgeRange or seedY >= (mc.hmHeight + 1) - mc.minEdgeRange:
			return True
		return False


	def GetInfluFromDistance(self, sinkValue, peakValue, searchRadius, distance):
		influence = peakValue
		maxDistance = math.sqrt(pow(float(searchRadius), 2) + pow(float(searchRadius), 2))
		#minDistance = 1.0
		influence -= ((peakValue - sinkValue) * (distance - 1.0)) / (maxDistance - 1.0)
		return influence


	def FindDistanceToPlateBoundary(self, x, y, searchRadius):
		minDistance = 10.0
		i = self.GetIndex(x, y)
		for yy in range(y - searchRadius, y + searchRadius):
			for xx in range(x - searchRadius, x + searchRadius):
				ii = self.GetIndex(xx, yy)
				if self.plateMap[i] != self.plateMap[ii]:
					distance = math.sqrt(pow(float(xx - x), 2) + pow(float(yy - y), 2))
					if distance < minDistance:
						minDistance = distance
		if minDistance == 10.0:
			return 0.0
		return minDistance


	def FillInLakes(self):
		#smaller lakes need to be filled in for now. The river system will
		#most likely recreate them later due to drainage calculation
		#according to certain rules. This makes the lakes look much better
		#and more sensible.
		am = AreaMap(mc.hmWidth, mc.hmHeight, True, True)
		am.defineAreas(isWaterMatch)
		oceanID = am.getOceanID()
		for y in range(mc.hmHeight):
			for x in range(mc.hmWidth):
				i = GetHmIndex(x, y)
				if self.IsBelowSeaLevel(x, y) and am.data[i] != oceanID:
					#check the size of this body of water, if too small, change to land
					for a in am.areaList:
						if a.ID == am.data[i] and a.size < mc.minInlandSeaSize:
							self.data[i] = self.seaLevelThreshold

class Plate:
	def __init__(self, ID, seedX, seedY):
		self.ID    = ID
		self.seedX = seedX
		self.seedY = seedY
		self.isOnMapEdge = False
		self.raiseOnly   = False
		self.angle = (PRand.random() * 360) - 180
		self.NW = 0
		self.NE = 1
		self.SE = 2
		self.SW = 3


	def GetQuadrant(self):
		if self.seedY < mc.hmHeight / 2:
			if self.seedX < mc.hmWidth / 2:
				return self.SW
			else:
				return self.SE
		else:
			if self.seedX < mc.hmWidth / 2:
				return self.NW
			else:
				return self.NE

class PlatePlot:
	def __init__(self, plateID, maxDistance):
		self.plateID = plateID
		self.distanceList = list()
		for i in range(mc.hmNumberOfPlates + 1):
			self.distanceList.append(maxDistance)

e2 = ElevationMap2()

##############################################################################
## PW3 Climate System
##############################################################################

class ClimateMap3:
	def __init__(self):
		return


	def GenerateTemperatureMap(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		aboveSeaLevelMap    = FloatMap()
		self.summerMap      = FloatMap()
		self.winterMap      = FloatMap()
		self.TemperatureMap = FloatMap()
		aboveSeaLevelMap.initialize(em.width,    em.height, em.wrapX, em.wrapY)
		self.summerMap.initialize(em.width,      em.height, em.wrapX, em.wrapY)
		self.winterMap.initialize(em.width,      em.height, em.wrapX, em.wrapY)
		self.TemperatureMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		for y in range(em.height):
			for x in range(em.width):
				i = aboveSeaLevelMap.GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					aboveSeaLevelMap.data[i] = 0.0
				else:
					aboveSeaLevelMap.data[i] = em.data[i] - em.seaLevelThreshold
		aboveSeaLevelMap.Normalize()
		zenith        = mc.tropicsLatitude
		topTempLat    = mc.topLatitude + zenith
		bottomTempLat = mc.bottomLatitude
		latRange = topTempLat - bottomTempLat
		for y in range(em.height):
			#LM - moved these 2 lines out of x loop, mwa ha ha...
			lat = self.summerMap.GetLatitudeForY(y)
			latPercent = (lat - bottomTempLat) / latRange
			temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
			for x in range(em.width):
				i = self.summerMap.GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					temp = temp * mc.maxWaterTemp + mc.minWaterTemp
				self.summerMap.data[i] = temp
		self.summerMap.Smooth(int(math.floor(em.width / 8.0)))
		self.summerMap.Normalize()
		zenith        = mc.tropicsLatitude * -1
		topTempLat    = mc.topLatitude
		bottomTempLat = mc.bottomLatitude + zenith
		latRange = topTempLat - bottomTempLat
		for y in range(em.height):
			#LM - moved these 2 out as well... MWAAAA ha HAAAAA!!!
			lat = self.winterMap.GetLatitudeForY(y)
			latPercent = (lat - bottomTempLat) / latRange
			temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
			for x in range(em.width):
				i = self.winterMap.GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					temp = temp * mc.maxWaterTemp + mc.minWaterTemp
				self.winterMap.data[i] = temp
		self.winterMap.Smooth(int(math.floor(em.width / 8.0)))
		self.winterMap.Normalize()
		topTempLat    = mc.topLatitude
		bottomTempLat = mc.bottomLatitude
		latRange = topTempLat - bottomTempLat
		for y in range(em.height):
			lat = self.TemperatureMap.GetLatitudeForY(y)
			latPercent = (lat - bottomTempLat) / latRange
			# winter and summer curves based on sine waves, when added together, produce another symmetric sine wave. No need to use here.
			temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
			for x in range(em.width):
				i = self.TemperatureMap.GetIndex(x, y)
				self.TemperatureMap.data[i] = temp * (1.0 - aboveSeaLevelMap.data[i])
		self.TemperatureMap.Normalize()


	def GenerateRainfallMap(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		geoMap                 = FloatMap()
		moistureMap            = FloatMap()
		rainfallSummerMap      = FloatMap()
		rainfallWinterMap      = FloatMap()
		rainfallGeostrophicMap = FloatMap()
		self.RainfallMap       = FloatMap()
		geoMap.initialize(em.width,                 em.height, em.wrapX, em.wrapY)
		rainfallSummerMap.initialize(em.width,      em.height, em.wrapX, em.wrapY)
		rainfallWinterMap.initialize(em.width,      em.height ,em.wrapX, em.wrapY)
		rainfallGeostrophicMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		self.RainfallMap.initialize(em.width,       em.height, em.wrapX, em.wrapY)
		for y in range(em.height):
			#AIAndy - moved these 2 lines out of x loop
			lat      = em.GetLatitudeForY(y)
			pressure = em.GetGeostrophicPressure(lat)
			for x in range(em.width):
				i = em.GetIndex(x, y)
				geoMap.data[i] = pressure
		geoMap.Normalize()
		sortedSummerMap = []
		sortedWinterMap = []
		for y in range(em.height):
			for x in range(em.width):
				i = em.GetIndex(x, y)
				sortedSummerMap.append((x, y, self.summerMap.data[i]))
				sortedWinterMap.append((x, y, self.winterMap.data[i]))
		sortedSummerMap.sort(lambda a, b: cmp(a[2], b[2]))
		sortedWinterMap.sort(lambda a, b: cmp(a[2], b[2]))
		sortedGeoMap = []
		for i in range(em.length):
			sortedGeoMap.append((0, 0, 0.0))
		xStart = 0
		xStop  = 0
		yStart = 0
		yStop  = 0
		incX   = 0
		incY   = 0
		geoIndex = 0
		str = ""
		for zone in range(6):
			topY    = em.GetYFromZone(zone, True)
			bottomY = em.GetYFromZone(zone, False)
			if not (topY == -1 and bottomY == -1):
				if topY == -1:
					topY = em.height - 1
				if bottomY == -1:
					bottomY = 0
				dir1, dir2 = em.GetGeostrophicWindDirections(zone)
				if (dir1 == mc.SW) or (dir1 == mc.SE):
					yStart = topY
					yStop  = bottomY - 1
					incY   = -1
				else:
					yStart = bottomY
					yStop  = topY + 1
					incY   = 1
				if dir2 == mc.W:
					xStart = em.width - 1
					xStop  = -1
					incX   = -1
				else:
					xStart = 0
					xStop = em.width
					incX = 1
				for y in range(yStart, yStop, incY):
					##each line should start on water to avoid vast areas without rain
					xxStart = xStart
					xxStop  = xStop
					for x in range(xStart, xStop, incX):
						if em.IsBelowSeaLevel(x, y):
							xxStart = x
							xxStop = x + em.width * incX
							break
					for x in range(xxStart, xxStop, incX):
						i = em.GetIndex(x, y)
						sortedGeoMap[geoIndex] = (x, y, geoMap.data[i])
						geoIndex += 1
		moistureMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		for i in range(len(sortedSummerMap)):
			x = sortedSummerMap[i][0]
			y = sortedSummerMap[i][1]
			self.DistributeRain(x, y, self.summerMap, rainfallSummerMap,      moistureMap, False)
		moistureMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		for i in range(len(sortedWinterMap)):
			x = sortedWinterMap[i][0]
			y = sortedWinterMap[i][1]
			self.DistributeRain(x, y, self.winterMap, rainfallWinterMap,      moistureMap, False)
		#AIAndy Bugfix - geostrophic rain disabled
		#LM - I disabled this in the original PW3 port due to it not working
		#due to the other bugs with the PW3 climate system, then promptly
		#forgot about it b/c I didn't understand how important it was. Sorry.
		moistureMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		for i in range(len(sortedGeoMap)):
			x = sortedGeoMap[i][0]
			y = sortedGeoMap[i][1]
			self.DistributeRain(x, y, geoMap,         rainfallGeostrophicMap, moistureMap, True)
		##zero below sea level for proper percent threshold finding
		for y in range(em.height):
			for x in range(em.width):
				i = em.GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					rainfallSummerMap.data[i]      = 0.0
					rainfallWinterMap.data[i]      = 0.0
					rainfallGeostrophicMap.data[i] = 0.0
		rainfallSummerMap.Normalize()
		rainfallWinterMap.Normalize()
		rainfallGeostrophicMap.Normalize()
		for y in range(em.height):
			for x in range(em.width):
				i = em.GetIndex(x, y)
				self.RainfallMap.data[i] = rainfallSummerMap.data[i] + rainfallWinterMap.data[i] + (rainfallGeostrophicMap.data[i] * mc.geostrophicFactor)
		self.RainfallMap.Normalize()


	def DistributeRain(self, x, y, pressureMap, RainfallMap, moistureMap, boolGeostrophic):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		i = em.GetIndex(x, y)
		upLiftSource = max(math.pow(pressureMap.data[i], mc.upLiftExponent), 1.0 - self.TemperatureMap.data[i])
		if em.IsBelowSeaLevel(x, y):
			moistureMap.data[i] = max(moistureMap.data[i], self.TemperatureMap.data[i])
		##make list of neighbors
		nList = []
		if boolGeostrophic:
			zone = em.GetZone(y)
			dir1, dir2 = em.GetGeostrophicWindDirections(zone)
			x1, y1 = GetNeighbor(x, y, dir1)
			ii = em.GetIndex(x1, y1)
			##neighbor must be on map and in same wind zone
			if ii >= 0 and (em.GetZone(y1) == em.GetZone(y)):
				nList.append((x1, y1))
			x2, y2 = GetNeighbor(x, y, dir2)
			ii = em.GetIndex(x2, y2)
			if ii >= 0:
				nList.append((x2, y2))
		else:
			#AIAndy Bugfix - climate hex evaluation
			for direction in range(1, 9):
				xx, yy = GetNeighbor(x, y, direction)
				ii = em.GetIndex(xx, yy)
				if ii >= 0 and pressureMap.data[i] <= pressureMap.data[ii]:
					nList.append((xx, yy))
		if len(nList) == 0 or (boolGeostrophic and len(nList) == 1):
			cost = moistureMap.data[i]
			RainfallMap.data[i] = cost
			return
		moisturePerNeighbor = moistureMap.data[i] / float(len(nList))
		##drop rain and pass moisture to neighbors
		for n in range(len(nList)):
			xx = nList[n][0]
			yy = nList[n][1]
			ii = em.GetIndex(xx, yy)
			upLiftDest = max(math.pow(pressureMap.data[ii], mc.upLiftExponent), 1.0 - self.TemperatureMap.data[ii])
			cost = self.GetRainCost(upLiftSource, upLiftDest)
			bonus = 0.0
			if em.GetZone(y) == mc.NPOLAR or em.GetZone(y) == mc.SPOLAR:
				bonus = mc.polarRainBoost
			if boolGeostrophic and len(nList) == 2:
				if n == 1:
					moisturePerNeighbor = (1.0 - mc.geostrophicLateralWindStrength) * moistureMap.data[i]
				else:
					moisturePerNeighbor = mc.geostrophicLateralWindStrength * moistureMap.data[i]
			RainfallMap.data[i] = RainfallMap.data[i] + cost * moisturePerNeighbor + bonus
			##pass to neighbor.
			moistureMap.data[ii] = moistureMap.data[ii] + moisturePerNeighbor - (cost * moisturePerNeighbor)


	def GetRainCost(self, upLiftSource, upLiftDest):
		cost = mc.minimumRainCost
		cost = max(mc.minimumRainCost, cost + upLiftDest - upLiftSource)
		if cost < 0.0:
			cost = 0.0
		return cost

c3 = ClimateMap3()

##############################################################################
## PWS Climate System
##############################################################################

class ClimateMapS:
	def __init__(self):
		return

	def GenerateTemperatureMap(self):
		print "Generating Temperature Map"
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		aboveSeaLevelMap     = FloatMap()
		self.TemperatureMap = FloatMap()
		self.TemperatureMap  = FloatMap()
		aboveSeaLevelMap.initialize(em.width,     em.height, em.wrapX, em.wrapY)
		self.TemperatureMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		self.TemperatureMap.initialize(em.width,  em.height, em.wrapX, em.wrapY)
		# Elevation
		for y in range(em.height):
			for x in range(em.width):
				i = aboveSeaLevelMap.GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					aboveSeaLevelMap.data[i] = 0.0
				else:
					aboveSeaLevelMap.data[i] = em.data[i] - em.seaLevelThreshold
		aboveSeaLevelMap.Normalize()
		# base temperature map based on solar exposure and including elevation lapse rate (in deg C)
		topTempLat    = mc.topLatitude
		bottomTempLat = mc.bottomLatitude
		latRange = topTempLat - bottomTempLat
		for y in range(em.height):
			lat = self.TemperatureMap.GetLatitudeForY(y)
			latPercent = (lat - bottomTempLat) / latRange
			# winter and summer curves based on sine waves, when added together, produce another symmetric sine wave. No need to use here.
			temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
			for x in range(em.width):
				i = self.TemperatureMap.GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					self.TemperatureMap.data[i] = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC
				else:
					self.TemperatureMap.data[i] = temp * (mc.maximumTemp - mc.minimumTemp) + mc.minimumTemp - aboveSeaLevelMap.data[i] * mc.maxElev * mc.tempLapse
		
		# ocean currents
		self.OceanCurrentU = FloatMap() # lateral velocity
		self.OceanCurrentV = FloatMap() # vertical velocity
		self.OceanCurrentU.initialize(em.width,    em.height, em.wrapX, em.wrapY)
		self.OceanCurrentV.initialize(em.width,    em.height, em.wrapX, em.wrapY)
		# North Hadley cell (CLOCKWISE)
		ymin = int( 0.0 *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		self.CurrentsCWcell(em, ymin, ymax)
		self.SmoothCurrentMap(em, ymin, ymax, 5)
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymax) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmin = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at max latitude
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymin) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmax = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at min latitude
		for y in range(ymin,ymax+1):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					i = self.TemperatureMap.GetIndex(x, y)
					# using a normalized zone temperature, add/subtract temperature based on N/S currents
					self.TemperatureMap.data[i] = max( 0, min( 1, (self.TemperatureMap.data[i] - Tmin)/(Tmax-Tmin) + mc.currentAmplFactor * self.OceanCurrentV.data[i] )) * (Tmax-Tmin) + Tmin
		# South Hadley cell (COUNTERCLOCKWISE)
		ymin = int( -mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( 0.0 *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		self.CurrentsCCWcell(em, ymin, ymax)
		self.SmoothCurrentMap(em, ymin, ymax, 5)
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymax) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmin = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at max latitude
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymin) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmax = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at min latitude
		for y in range(ymin,ymax+1):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					i = self.TemperatureMap.GetIndex(x, y)
					# using a normalized zone temperature, add/subtract temperature based on N/S currents
					self.TemperatureMap.data[i] = max( 0, min( 1, (self.TemperatureMap.data[i] - Tmin)/(Tmax-Tmin) + mc.currentAmplFactor * self.OceanCurrentV.data[i] )) * (Tmax-Tmin) + Tmin
		# North Ferrel cell (COUNTERCLOCKWISE)
		ymin = int( mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		self.CurrentsCCWcell(em, ymin, ymax)
		self.SmoothCurrentMap(em, ymin, ymax, 5)
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymax) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmin = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at max latitude
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymin) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmax = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at min latitude
		for y in range(ymin,ymax+1):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					i = self.TemperatureMap.GetIndex(x, y)
					# using a normalized zone temperature, add/subtract temperature based on N/S currents
					self.TemperatureMap.data[i] = max( 0, min( 1, (self.TemperatureMap.data[i] - Tmin)/(Tmax-Tmin) + mc.currentAmplFactor * self.OceanCurrentV.data[i] )) * (Tmax-Tmin) + Tmin
		# South Ferrel cell (CLOCKWISE)
		ymin = int( -mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( -mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		self.CurrentsCWcell(em, ymin, ymax)
		self.SmoothCurrentMap(em, ymin, ymax, 5)
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymax) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmin = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at max latitude
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymin) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmax = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at min latitude
		for y in range(ymin,ymax+1):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					i = self.TemperatureMap.GetIndex(x, y)
					# using a normalized zone temperature, add/subtract temperature based on N/S currents
					self.TemperatureMap.data[i] = max( 0, min( 1, (self.TemperatureMap.data[i] - Tmin)/(Tmax-Tmin) + mc.currentAmplFactor * self.OceanCurrentV.data[i] )) * (Tmax-Tmin) + Tmin
		# North Polar cell (CLOCKWISE)
		ymin = int( mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( mc.topLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		self.CurrentsCWcell(em, ymin, ymax)
		self.SmoothCurrentMap(em, ymin, ymax, 5)
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymax) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmin = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at max latitude
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymin) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmax = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at min latitude
		for y in range(ymin,ymax+1):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					i = self.TemperatureMap.GetIndex(x, y)
					# using a normalized zone temperature, add/subtract temperature based on N/S currents
					self.TemperatureMap.data[i] = max( 0, min( 1, (self.TemperatureMap.data[i] - Tmin)/(Tmax-Tmin) + mc.currentAmplFactor * self.OceanCurrentV.data[i] )) * (Tmax-Tmin) + Tmin
		# South POLAR cell (COUNTERCLOCKWISE)
		ymin = int( mc.bottomLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( -mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		self.CurrentsCCWcell(em, ymin, ymax)
		self.SmoothCurrentMap(em, ymin, ymax, 5)
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymax) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmin = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at max latitude
		latPercent = (self.TemperatureMap.GetLatitudeForY(ymin) - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
		temp = math.sin(latPercent * math.pi * 2.0 - math.pi * 0.5) * 0.5 + 0.5
		Tmax = temp * (mc.maxWaterTempC - mc.minWaterTempC) + mc.minWaterTempC # average ocean temperature at min latitude
		for y in range(ymin,ymax+1):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					i = self.TemperatureMap.GetIndex(x, y)
					# using a normalized zone temperature, add/subtract temperature based on N/S currents
					self.TemperatureMap.data[i] = max( 0, min( 1, (self.TemperatureMap.data[i] - Tmin)/(Tmax-Tmin) + mc.currentAmplFactor * self.OceanCurrentV.data[i] )) * (Tmax-Tmin) + Tmin
		self.SmoothTemperature(em, mc.PWSclimeSmoothingRadius) # smooth to a radius of 5, ocean temps not changed (warm the land around warm currents, viceversa)
		self.TemperatureMap.Smooth(mc.PWSclimeSmoothingRadius) # another smoothing including ocean temperatures
		
		# With currents and their temperature changes established, create wind maps
		self.WindU = FloatMap() # lateral velocity
		self.WindV = FloatMap() # vertical velocity
		self.WindU.initialize(em.width,    em.height, em.wrapX, em.wrapY)
		self.WindV.initialize(em.width,    em.height, em.wrapX, em.wrapY)
		# Solar and Coriolis winds:
		# North Hadley cell (South, West)
		ymin = int( 0.0 *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		for y in range(ymin,ymax):
			Sv = ( - float(y-ymin)/float(ymax-ymin)) # -1 at ymax, 0 and ymin
			Su = -(1.0 - float(y-ymin)/float(ymax-ymin)) * (1 - 2*abs(float(y)/em.height - 0.5)) # 0 at ymax, -1 at ymin
			for x in range(em.width):
				i = self.WindU.GetIndex(x, y)
				self.WindU.data[i] = Su
				self.WindV.data[i] = Sv
		# South Hadley cell (North, West)
		ymin = int( -mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( 0.0 *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		for y in range(ymin,ymax):
			Sv = (1.0 - float(y-ymin)/float(ymax-ymin)) # 0 at ymax, 1 and ymin
			Su = -(float(y-ymin)/float(ymax-ymin)) * (1 - 2*abs(float(y)/em.height - 0.5)) # 0 at ymin, -1 at ymax
			for x in range(em.width):
				i = self.WindU.GetIndex(x, y)
				self.WindU.data[i] = Su
				self.WindV.data[i] = Sv
		# North Ferrel cell (North, East)
		ymin = int( mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		for y in range(ymin,ymax):
			Sv = (1.0 - float(y-ymin)/float(ymax-ymin)) # 0 at ymax, 1 and ymin
			Su = (float(y-ymin)/float(ymax-ymin)) * (1 - 2*abs(float(y)/em.height - 0.5)) # 1 at ymax, 0 at ymin
			for x in range(em.width):
				i = self.WindU.GetIndex(x, y)
				self.WindU.data[i] = Su
				self.WindV.data[i] = Sv
		# South Ferrel cell (South, East)
		ymin = int( -mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( -mc.horseLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		for y in range(ymin,ymax):
			Sv = ( - float(y-ymin)/float(ymax-ymin)) # -1 at ymax, 0 and ymin
			Su = (1.0-float(y-ymin)/float(ymax-ymin)) * (1 - 2*abs(float(y)/em.height - 0.5)) # 0 at ymax, 1 at ymin
			for x in range(em.width):
				i = self.WindU.GetIndex(x, y)
				self.WindU.data[i] = Su
				self.WindV.data[i] = Sv
		# North Polar cell (South, West)
		ymin = int( mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( mc.topLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		for y in range(ymin,ymax):
			Sv = ( - float(y-ymin)/float(ymax-ymin)) # -1 at ymax, 0 and ymin
			Su = -(1.0 - float(y-ymin)/float(ymax-ymin)) * (1 - 2*abs(float(y)/em.height - 0.5)) # 0 at ymax, -1 at ymin
			for x in range(em.width):
				i = self.WindU.GetIndex(x, y)
				self.WindU.data[i] = Su
				self.WindV.data[i] = Sv
		# South Polar cell (North, West)
		ymin = int( mc.bottomLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		ymax = int( -mc.polarFrontLatitude *1.0*em.height/(mc.topLatitude-mc.bottomLatitude)+em.height/2.0)
		for y in range(ymin,ymax):
			Sv = (1.0 - float(y-ymin)/float(ymax-ymin)) # 0 at ymax, 1 and ymin
			Su = -(float(y-ymin)/float(ymax-ymin)) * (1 - 2*abs(float(y)/em.height - 0.5)) # 0 at ymin, -1 at ymax
			for x in range(em.width):
				i = self.WindU.GetIndex(x, y)
				self.WindU.data[i] = Su
				self.WindV.data[i] = Sv
		# Temperature/Pressure Gradient winds:
		if em.wrapY:
			ymin = 0
			ymax = em.height
		else:
			ymin = 1
			ymax = em.height-1
		if em.wrapX:
			xmin = 0
			xmax = em.width
		else:
			xmin = 1
			xmax = em.width-1
		for y in range(ymin,ymax):
			for x in range(xmin,xmax):
				i = self.TemperatureMap.GetIndex(x, y)
				ii = self.TemperatureMap.GetIndex((x+1)%em.width, y)
				im = self.TemperatureMap.GetIndex((x-1)%em.width, y)
				jj = self.TemperatureMap.GetIndex(x, (y+1)%em.height)
				jm = self.TemperatureMap.GetIndex(x, (y-1)%em.height)
				self.WindU.data[i] += mc.tempGradientFactor*0.5*(self.TemperatureMap.data[ii] - self.TemperatureMap.data[im])
				self.WindV.data[i] += mc.tempGradientFactor*0.5*(self.TemperatureMap.data[jj] - self.TemperatureMap.data[jm])
		# Finally, block/divert wind at mountain ranges:
		sign = lambda a: (a>0) - (a<0)
		for y in range(em.height):
			for x in range(em.width):
				i = self.WindU.GetIndex(x,y)
				if tm.pData[i] == mc.PEAK:
					# divert the wind
					xx = x-sign(self.WindU.data[i])
					yy = y-sign(self.WindV.data[i])
					if em.wrapX:
						xx = xx%em.width
					else:
						xx = max(0,min(em.width-1,xx))
					if em.wrapY:
						yy = yy%em.height
					else:
						yy = max(0,min(em.height-1,yy))
					ii = self.WindU.GetIndex(xx,y)
					jj = self.WindU.GetIndex(x,yy)
					self.WindV.data[ii] += self.WindU.data[ii] * sign(self.WindV.data[ii])
					self.WindU.data[ii] = 0
					self.WindU.data[jj] += self.WindV.data[jj] * sign(self.WindU.data[jj])
					self.WindV.data[jj] = 0
					# set wind at peak to zero
					self.WindU.data[i] = 0
					self.WindV.data[i] = 0
		self.SmoothWindMap(em, 5) # smooth wind patterns out without changing peak zeros
		self.TemperatureMap.Normalize()
		
		# make the last few polar tiles cold
		for y in range(0,5):
			for x in range(em.width):
				i = self.TemperatureMap.GetIndex(x,y)
				self.TemperatureMap.data[i] = self.TemperatureMap.data[i] * (float(y)/5)
		for y in range(em.height-5,em.height):
			for x in range(em.width):
				i = self.TemperatureMap.GetIndex(x,y)
				self.TemperatureMap.data[i] = self.TemperatureMap.data[i] * (-float(y-em.height)/5)

	def GenerateRainfallMap(self):
		print "Generating Rainfall Map"
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		moistureMap                  = FloatMap()
		self.RainfallMap             = FloatMap()
		self.ConvectionRainfallMap   = FloatMap()
		self.OrographicRainfallMap   = FloatMap()
		self.WeatherFrontRainfallMap = FloatMap()
		moistureMap.initialize(em.width,                  em.height, em.wrapX, em.wrapY)
		self.RainfallMap.initialize(em.width,             em.height, em.wrapX, em.wrapY)
		self.ConvectionRainfallMap.initialize(em.width,   em.height, em.wrapX, em.wrapY)
		self.OrographicRainfallMap.initialize(em.width,   em.height, em.wrapX, em.wrapY)
		self.WeatherFrontRainfallMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		# creat moist air above water bodies
		for y in range(em.height):
			for x in range(em.width):
				i = moistureMap.GetIndex(x,y)
				if em.IsBelowSeaLevel(x,y):
					moistureMap.data[i] = self.TemperatureMap.data[i]
				else:
					moistureMap.data[i] = 0.5*(1-self.TemperatureMap.data[i]) # base value for land
		# before moving by wind patterns, diffuse some of the moisture onto land
		moistureMap.Smooth(mc.PWSclimeSmoothingRadius)
		for y in range(em.height):
			for x in range(em.width):
				if not em.IsBelowSeaLevel(x,y):
					moisture = 0.0
					n = 0.0
					for dir in range(1,9):
						xx,yy = self.GetNeighbourInDir(em, x, y, dir)
						if xx>=0:
							if em.IsBelowSeaLevel(xx,yy):
								ii = moistureMap.GetIndex(xx, yy)
								moisture += moistureMap.data[ii]
								n += 1.0
					if n > 0.0:
						i = moistureMap.GetIndex(x, y)
						moistureMap.data[i] += 0.5*moisture/n # add some moisture to coastal land tiles
		
		# using wind patterns, move moisture to land
		i = range(len(moistureMap.data))
		counter = 0
		sign = lambda a: (a>0) - (a<0)
		while len(i) and counter < 3*em.width*em.height:
			counter += 1
			if moistureMap.data[i[0]] < 0.0000001:
				del i[0]
				continue
			x = i[0]%em.width
			y = int(i[0]/em.width)
			if not em.IsBelowSeaLevel(x,y):
				del i[0]
				continue
			# indices, going TO
			xx = x+sign(self.WindU.data[i[0]])
			yy = y+sign(self.WindV.data[i[0]])
			if em.wrapX:
				xx = xx%em.width
			else:
				xx = max(0,min(em.width-1,xx))
			if em.wrapY:
				yy = yy%em.height
			else:
				yy = max(0,min(em.height-1,yy))
			ii = self.WindU.GetIndex(xx,y)
			jj = self.WindU.GetIndex(x,yy)
			moistureMap.data[ii] += abs(self.WindU.data[i[0]])/max(0.0000001,abs(self.WindU.data[i[0]])+abs(self.WindV.data[i[0]])) * moistureMap.data[i[0]]
			moistureMap.data[jj] += abs(self.WindV.data[i[0]])/max(0.0000001,abs(self.WindU.data[i[0]])+abs(self.WindV.data[i[0]])) * moistureMap.data[i[0]]
			moistureMap.data[i[0]] = 0.0
			del i[0]
			if em.IsBelowSeaLevel(xx,y) and ii not in i:
				i.append(ii)
			if em.IsBelowSeaLevel(x,yy) and jj not in i:
				i.append(jj)
		
		# calculate the rain factor: convective (temperature), orographic (change in altitude), frontal (temperature gradient)
		for y in range(em.height):
			for x in range(em.width):
				i = self.RainfallMap.GetIndex(x,y)
				if not em.IsBelowSeaLevel(x,y):
					self.ConvectionRainfallMap.data[i] = self.TemperatureMap.data[i]
					# indices, coming FROM
					xx = x-sign(self.WindU.data[i])
					yy = y-sign(self.WindV.data[i])
					if em.wrapX:
						xx = xx%em.width
					else:
						xx = max(0,min(em.width-1,xx))
					if em.wrapY:
						yy = yy%em.height
					else:
						yy = max(0,min(em.height-1,yy))
					ii = self.WindU.GetIndex(xx,y)
					jj = self.WindU.GetIndex(x,yy)
					self.OrographicRainfallMap.data[i] = (max(0, em.data[i]-em.data[ii])*abs(self.WindU.data[i])/max(0.0000001,abs(self.WindU.data[i])+abs(self.WindV.data[i])) + max(0, em.data[i]-em.data[jj])*abs(self.WindV.data[i])/max(0.0000001,abs(self.WindU.data[i])+abs(self.WindV.data[i])))
					# indices, going TO
					xx = x+sign(self.WindU.data[i])
					yy = y+sign(self.WindV.data[i])
					if em.wrapX:
						xx = xx%em.width
					else:
						xx = max(0,min(em.width-1,xx))
					if em.wrapY:
						yy = yy%em.height
					else:
						yy = max(0,min(em.height-1,yy))
					ii = self.WindU.GetIndex(xx,y)
					jj = self.WindU.GetIndex(x,yy)
					self.WeatherFrontRainfallMap.data[i] = (max(0, self.TemperatureMap.data[i]-self.TemperatureMap.data[ii])*abs(self.WindU.data[i])/max(0.0000001,abs(self.WindU.data[i])+abs(self.WindV.data[i])) + max(0, self.TemperatureMap.data[i]-self.TemperatureMap.data[jj])*abs(self.WindV.data[i])/max(0.0000001,abs(self.WindU.data[i])+abs(self.WindV.data[i])))
				else:
					# remove stray moisture spots from oceans
					moistureMap.data[i] = 0
		self.ConvectionRainfallMap.Normalize()
		self.OrographicRainfallMap.Normalize()
		self.WeatherFrontRainfallMap.Normalize()
		
		# Now move that moisture around the land and distribute the rain
		i = range(len(moistureMap.data))
		counter = 0
		sign = lambda a: (a>0) - (a<0)
		while len(i) and counter < 3*em.width*em.height:
			counter += 1
			x = i[0]%em.width
			y = int(i[0]/em.width)
			if em.IsBelowSeaLevel(x,y):
				del i[0]
				continue
			# if abs(em.GetLatitudeForY(y)) > mc.polarFrontLatitude:
				# bonus = mc.polarRainBoost
			# else:
				# bonus = 0.0
			rainFactor = max(0.0, mc.rainOverallFactor * (mc.rainConvectionFactor * self.ConvectionRainfallMap.data[i[0]] + mc.rainOrographicFactor * self.OrographicRainfallMap.data[i[0]] + mc.rainFrontalFactor * self.WeatherFrontRainfallMap.data[i[0]]))
			self.RainfallMap.data[i[0]] = min(rainFactor, moistureMap.data[i[0]]) #+ bonus
			moistureMap.data[i[0]] = max(0.0,moistureMap.data[i[0]] - self.RainfallMap.data[i[0]])
			if moistureMap.data[i[0]]>0.0:
				# distibute moisture by wind
				# indices, going TO
				xx = x+sign(self.WindU.data[i[0]])
				yy = y+sign(self.WindV.data[i[0]])
				if em.wrapX:
					xx = xx%em.width
				else:
					xx = max(0,min(em.width-1,xx))
				if em.wrapY:
					yy = yy%em.height
				else:
					yy = max(0,min(em.height-1,yy))
				ii = self.WindU.GetIndex(xx,y)
				jj = self.WindU.GetIndex(x,yy)
				moistureMap.data[ii] += abs(self.WindU.data[i[0]])/max(0.0000001,abs(self.WindU.data[i[0]])+abs(self.WindV.data[i[0]])) * moistureMap.data[i[0]]
				moistureMap.data[jj] += abs(self.WindV.data[i[0]])/max(0.0000001,abs(self.WindU.data[i[0]])+abs(self.WindV.data[i[0]])) * moistureMap.data[i[0]]
				moistureMap.data[i[0]] = 0
				del i[0]
				if ii not in i:
					i.append(ii)
				if jj not in i:
					i.append(jj)
			else:
				del i[0]
		self.SmoothRain(em, mc.PWSclimeSmoothingRadius/2)
		self.RainfallMap.Normalize()
		# add some perlin noise to ensure variabiability and succinct percentage values
		rainPerlinMap = FloatMap()
		inputNoise = FloatMap()
		rainPerlinMap.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		inputNoise.initialize(mc.width, mc.height, mc.WrapX, mc.WrapY)
		for i in range(rainPerlinMap.length):
			rainPerlinMap.data[i] = 0.0
		inputNoise.GenerateNoise()
		inputNoise.Normalize()
		for y in range(rainPerlinMap.height):
			for x in range(rainPerlinMap.width):
				i = rainPerlinMap.GetIndex(x,y)
				rainPerlinMap.data[i] = GetPerlinNoise(x,  y, rainPerlinMap.width, rainPerlinMap.height, 0.08, 1.0, 0.3, 6, inputNoise)
		rainPerlinMap.Normalize()
		for i in range(em.length):
			self.RainfallMap.data[i] += mc.rainPerlinFactor*rainPerlinMap.data[i]
		
		if mc.RiverGenerator == 2:
			# generate rivers here, we will add some rain due to lakes
			self.GenerateRiverMap()
			# create rain from lakes
			for y in range(em.height):
				for x in range(em.width):
					j = GetIndex(x,y)
					if tm.pData[j] == mc.WATER and not em.IsBelowSeaLevel(x,y):
						moistureMap.data[j] += self.TemperatureMap.data[j]
						xx = x+sign(self.WindU.data[j])
						yy = y+sign(self.WindV.data[j])
						if em.wrapX:
							xx = xx%em.width
						else:
							xx = max(0,min(em.width-1,xx))
						if em.wrapY:
							yy = yy%em.height
						else:
							yy = max(0,min(em.height-1,yy))
						ii = self.WindU.GetIndex(xx,y)
						jj = self.WindU.GetIndex(x,yy)
						moistureMap.data[ii] += abs(self.WindU.data[j])/max(0.0000001,abs(self.WindU.data[j])+abs(self.WindV.data[j])) * moistureMap.data[j]
						moistureMap.data[jj] += abs(self.WindV.data[j])/max(0.0000001,abs(self.WindU.data[j])+abs(self.WindV.data[j])) * moistureMap.data[j]
						moistureMap.data[j] = 0
						i = [ii,jj]
						while len(i):
							x = i[0]%em.width
							y = int(i[0]/em.width)
							if em.IsBelowSeaLevel(x,y):
								del i[0]
								continue
							rainFactor = max(0.0, mc.rainOverallFactor * (mc.rainConvectionFactor * self.ConvectionRainfallMap.data[i[0]] + mc.rainOrographicFactor * self.OrographicRainfallMap.data[i[0]] + mc.rainFrontalFactor * self.WeatherFrontRainfallMap.data[i[0]]))
							self.RainfallMap.data[i[0]] = min(rainFactor, moistureMap.data[i[0]]) #+ bonus
							moistureMap.data[i[0]] = max(0.0,moistureMap.data[i[0]] - self.RainfallMap.data[i[0]])
							if moistureMap.data[i[0]]>0.0:
								# distibute moisture by wind
								# indices, going TO
								xx = x+sign(self.WindU.data[i[0]])
								yy = y+sign(self.WindV.data[i[0]])
								if em.wrapX:
									xx = xx%em.width
								else:
									xx = max(0,min(em.width-1,xx))
								if em.wrapY:
									yy = yy%em.height
								else:
									yy = max(0,min(em.height-1,yy))
								ii = self.WindU.GetIndex(xx,y)
								jj = self.WindU.GetIndex(x,yy)
								moistureMap.data[ii] += abs(self.WindU.data[i[0]])/max(0.0000001,abs(self.WindU.data[i[0]])+abs(self.WindV.data[i[0]])) * moistureMap.data[i[0]]
								moistureMap.data[jj] += abs(self.WindV.data[i[0]])/max(0.0000001,abs(self.WindU.data[i[0]])+abs(self.WindV.data[i[0]])) * moistureMap.data[i[0]]
								moistureMap.data[i[0]] = 0
								del i[0]
								if not em.IsBelowSeaLevel(xx,y) and ii not in i:
									i.append(ii)
								if not em.IsBelowSeaLevel(x,yy) and jj not in i:
									i.append(jj)
							else:
								del i[0]
		self.SmoothRain(em, mc.PWSclimeSmoothingRadius/2)
		self.RainfallMap.Normalize()
	
	def GenerateRiverMap(self):
		print "--------------------"
		print "Generating River Map"
		print "--------------------"
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		#averageHeightMap, flowMap, averageRainfallMap and drainageMap are offset from the other maps such that
		#each element coincides with a four tile intersection on the game map
		self.averageHeightMap   = array('d')
		self.drainageMap        = array('d')
		self.basinID            = array('i')
		self.riverMap           = array('i')
		#initialize maps with zeros
		for i in range(em.length):
			self.averageHeightMap.append(0.0)
			self.drainageMap.append(0.0)
			self.basinID.append(0)
			self.riverMap.append(mc.NR)
		riverRainMap = self.RainfallMap.data[:] # copy, not pointer
		# add "glacier" sources by adding rainfall to peak tiles. If too cold, no glacier melt, if too hot, no glaciers:
		for i in range(em.length):
			if tm.pData[i] == mc.PEAK:
				riverRainMap[i] = mc.riverGlacierSourceFactor*self.TemperatureMap.data[i]*(1.0-self.TemperatureMap.data[i])
		# collect average height, flowdir, drainage for each intersection point
		smoothedElevation = FloatMap()
		smoothedElevation.initialize(em.width,em.height, em.wrapX, em.wrapY)
		smoothedElevation.data = em.data[:]
		# smoothedElevation.Smooth(10)
		hlist = list()
		for y in range(em.height):
			for x in range(em.width):
				# average height
				i = GetIndex(x, y)
				havg = 0.0
				ravg = 0.0
				n = 0.0
				dir = mc.NR
				for yy in range(y, y+2):
					for xx in range(x, x+2):
						ii = GetIndex(xx, yy)
						if ii >= 0:
							if not em.IsBelowSeaLevel(xx,yy):
								havg += smoothedElevation.data[ii]
								ravg += riverRainMap[ii]
								n += 1.0
							else:
								dir = mc.O
								self.riverMap[i] = mc.O
				if n>=2:
					self.averageHeightMap[i] = havg/n
					hlist.append([i,x,y,havg/n,ravg/n,dir])
		hlist = sorted(hlist, key = lambda x: x[3])
		# collect all the river basins
		uID = 0
		basins = list()
		while len(hlist)>0:
			uID += 1
			i,x,y,h,r,D = hlist[0]
			self.basinID[i] = uID
			basinlist = list()
			basinlist.append(hlist[0])
			del hlist[0]
			pts = list()
			while len(basinlist)>0:
				i,x,y,h,r,D = basinlist[0]
				pts.append([i,x,y,h,r,D,0.0]) # add dir and drainage
				del basinlist[0]
				self.basinID[i] = uID
				# check all neighbours for higher point
				for dir in range(1, 5):
					xx, yy = GetNeighbor(x, y, dir)
					ii = GetIndex(xx, yy)
					if ii >= 0 and self.averageHeightMap[ii]>=h:
						idx = [ n for n in range(len(hlist)) if hlist[n][0] == ii]
						if len(idx)>0:
							basinlist.append(hlist[idx[0]])
							del hlist[idx[0]]
			# basin size and average rainfall
			n = len(pts)
			ravg = sum([i[4] for i in pts])/n
			basins.append([uID,n,ravg,pts])
		# for each basin, add rivers
		basins = sorted(basins, key = lambda x: x[1], reverse=True)
		for b in basins:
			uID,n,ravg,pts = b
			if n > mc.minRiverBasin:
				pts = sorted(pts, key = lambda x: x[3], reverse=True)
				# starting at tallest point, drain to lowest via most direct (downward) route
				for p in pts:
					# add rainfall to drainage
					p[6] += p[4]
					i,x,y,h,r,dir,dr = p
					if not dir == mc.O:
						# find min neighbour, add rainfall as drainage there
						hlist = list()
						for dir in range(1,5):
							xx, yy = GetNeighbor(x, y, dir)
							ii = GetIndex(xx, yy)
							if ii >= 0 and ii in [i[0] for i in pts]:
								hlist.append(self.averageHeightMap[ii])
							else:
								hlist.append(100.0)
						if min(hlist) < h:
							# minimum found
							dir = hlist.index(min(hlist))+1
							p[5] = dir
							# drain into neighbour
							xx, yy = GetNeighbor(x, y, dir)
							ii = GetIndex(xx, yy)
							idx = [ n for n in range(len(pts)) if pts[n][0] == ii]
							pts[idx[0]][6] += dr
						else:
							p[5] = mc.L
				# with drainages and flow directions define, allocate the rivers
				l = [p[6] for p in pts if p[6] > 0.0 and p[5] > 0 and p[5] < 5]
				if len(l)>mc.minRiverBasin:
					min_length = max(0,min(len(l)-1,int(math.ceil(math.sqrt(mc.riverLengthFactor*len(l))/2.0))))
					l.sort(reverse=True)
					max_threshold = l[min_length]
					river_threshold =  min(max_threshold,mc.PWSriverthreshold)
					for p in pts:
						i,x,y,h,r,dir,dr = p
						if dr >= river_threshold:
							self.riverMap[i] = dir
							self.drainageMap[i] = dr
		opp = lambda x: x + (x%2)*2-1
		# put in lakes
		for y in range(em.height):
			for x in range(em.width):
				i = GetIndex(x, y)
				if self.riverMap[i] == mc.L:
					# first check that there is a river connected:
					river = False
					for dir in range(1,5):
						xx, yy = GetNeighbor(x, y, dir)
						ii = GetIndex(xx, yy)
						if ii >= 0 and self.riverMap[ii] == opp(dir):
							river = True
					# check for oceans, neighbouring lakes, neighbouring river basins, opposite of incoming rivers, and lowest altitude in that order of preference
					if river:
						# SW tile
						lakeValueSW = 2.0
						for dir in [mc.S,mc.W]:
							xx, yy = GetNeighbor(x, y, dir)
							ii = GetIndex(xx, yy)
							if ii>=0 and self.riverMap[ii] == opp(dir):
								lakeValueSW = 0.0 # (0-2) opposite other rivers
						lakeValueSW += (1-em.data[i]) # (0-1) lower height is higher valued
						for dir in [mc.S,mc.SW,mc.W]:
							xx, yy = GetNeighbor(x, y, dir)
							ii = GetIndex(xx, yy)
							if ii>=0 and self.riverMap[ii] > 0 and self.riverMap[ii] < 5 and not self.basinID[ii] == self.basinID[i]:
								lakeValueSW += 4.0 # (4-12) number of rivers from other basins
						for dir in [mc.S,mc.SW,mc.W]:
							xx, yy = GetNeighbor(x, y, dir)
							ii = GetIndex(xx, yy)
							if ii>=0 and self.riverMap[ii] == mc.L:
								lakeValueSW += 16.0 # (16-48) number of lake nodes
						ii = GetIndex(x-1, y)
						if ii>=0 and tm.pData[ii] == mc.WATER:
							lakeValueSW += 64.0
						ii = GetIndex(x, y-1)
						if ii>=0 and tm.pData[ii] == mc.WATER:
							lakeValueSW += 64.0 # (8-16) neighbouring coasts
						# SE tile
						ise = GetIndex(x+1, y)
						if ise>=0:
							lakeValueSE = 2.0
							for dir in [mc.S,mc.E]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] == opp(dir):
									lakeValueSE = 0.0 # (0-2) opposite other rivers
							lakeValueSE += (1-em.data[ise]) # (0-1) lower height is higher valued
							for dir in [mc.S,mc.SE,mc.E]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] > 0 and self.riverMap[ii] < 5 and not self.basinID[ii] == self.basinID[i]:
									lakeValueSE += 4.0 # (4-12) number of rivers from other basins
							for dir in [mc.S,mc.SE,mc.E]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] == mc.L:
									lakeValueSE += 16.0 # (16-48) number of lake nodes
							ii = GetIndex(x+2, y)
							if ii>=0 and tm.pData[ii] == mc.WATER:
								lakeValueSE += 64.0
							ii = GetIndex(x+1, y-1)
							if ii>=0 and tm.pData[ii] == mc.WATER:
								lakeValueSE += 64.0 # (8-16) neighbouring coasts
						else:
							lakeValueSE = 0.0
						# NW tile
						inw = GetIndex(x, y+1)
						if inw>=0:
							lakeValueNW = 2.0
							for dir in [mc.N,mc.W]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] == opp(dir):
									lakeValueNW = 0.0 # (0-2) opposite other rivers
							lakeValueNW += (1-em.data[inw]) # (0-1) lower height is higher valued
							for dir in [mc.N,mc.NW,mc.W]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] > 0 and self.riverMap[ii] < 5 and not self.basinID[ii] == self.basinID[i]:
									lakeValueNW += 4.0 # (4-12) number of rivers from other basins
							for dir in [mc.N,mc.NW,mc.W]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] == mc.L:
									lakeValueNW += 16.0 # (16-48) number of lake nodes
							ii = GetIndex(x-1, y+1)
							if ii>=0 and tm.pData[ii] == mc.WATER:
								lakeValueNW += 64.0
							ii = GetIndex(x, y+2)
							if ii>=0 and tm.pData[ii] == mc.WATER:
								lakeValueNW += 64.0 # (8-16) neighbouring coasts
						else:
							lakeValueNW = 0.0
						# NE tile
						ine = GetIndex(x+1, y+1)
						if ine>=0:
							lakeValueNE = 2.0
							for dir in [mc.N,mc.E]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] == opp(dir):
									lakeValueNE = 0.0 # (0-2) opposite other rivers
							lakeValueNE += (1-em.data[ine]) # (0-1) lower height is higher valued
							for dir in [mc.N,mc.NE,mc.E]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] > 0 and self.riverMap[ii] < 5 and not self.basinID[ii] == self.basinID[i]:
									lakeValueNE += 4.0 # (4-12) number of rivers from other basins
							for dir in [mc.N,mc.NE,mc.E]:
								xx, yy = GetNeighbor(x, y, dir)
								ii = GetIndex(xx, yy)
								if ii>=0 and self.riverMap[ii] == mc.L:
									lakeValueNE += 16.0 # (16-48) number of lake nodes
							ii = GetIndex(x-1, y+1)
							if ii>=0 and tm.pData[ii] == mc.WATER:
								lakeValueNE += 64.0
							ii = GetIndex(x, y+2)
							if ii>=0 and tm.pData[ii] == mc.WATER:
								lakeValueNE += 64.0 # (8-16) neighbouring coasts
						else:
							lakeValueNE = 0.0
						l = [lakeValueSW,lakeValueSE,lakeValueNW,lakeValueNE]
						choice = l.index(max(l))
						if choice == 0:
							tm.pData[i] = mc.WATER
							xi = x
							yi = y
						elif choice == 1:
							tm.pData[ise] = mc.WATER
							self.riverMap[ise] = mc.L
							xi = x+1
							yi = y
						elif choice == 2:
							tm.pData[inw] = mc.WATER
							self.riverMap[inw] = mc.L
							xi = x
							yi = y+1
						elif choice == 3:
							tm.pData[ine] = mc.WATER
							self.riverMap[ine] = mc.L
							xi = x+1
							yi = y+1
						lakesize = min(int(mc.lakeSizeFactor*self.drainageMap[i]),mc.maxLakeSize)
						while lakesize > 0:
							lakesize -= 1
							hlist = list()
							dlist = list()
							ocean = False
							for dir in range(1,5):
								xx, yy = GetNeighbor(xi, yi, dir)
								ii = GetIndex(xx, yy)
								if ii>=0:
									if em.IsBelowSeaLevel(xx,yy):
										ocean == True
										break
									elif not tm.pData[ii] == mc.WATER:
										hlist.append(em.data[ii])
										dlist.append(dir)
							if len(hlist)==0 or ocean:
								break
							nextlakedir = dlist[hlist.index(min(hlist))]
							xi, yi = GetNeighbor(xi, yi, nextlakedir)
							ii = GetIndex(xi, yi)
							tm.pData[ii] = mc.WATER
							self.riverMap[ii] = mc.L
					else:
						self.riverMap[i] = mc.NR
		# clean up lakes
		for y in range(em.height):
			for x in range(em.width):
				i = GetIndex(x,y)
				if tm.pData[i] == mc.WATER and not em.IsBelowSeaLevel(x,y):
					 self.cleanLake(x, y)
		# clean up rivers
		# remove single rivers
		for y in range(em.height):
			for x in range(em.width):
				i = GetIndex(x, y)
				if self.riverMap[i] > 0 and self.riverMap[i] < 5:
					single_river = True
					xx, yy = GetNeighbor(x, y, self.riverMap[i])
					ii = GetIndex(xx, yy)
					if ii >= 0 and self.riverMap[ii] > 0 and self.riverMap[ii] < 5:
						single_river = False
					dlist = range(1,5)
					dlist.remove(self.riverMap[i])
					for dir in dlist:
						xx, yy = GetNeighbor(x, y, dir)
						ii = GetIndex(xx, yy)
						if ii >= 0 and self.riverMap[ii] == opp(dir):
							single_river = False
							break
					if single_river:
						self.riverMap[i] = mc.NR
		# remove rivers spawning parallel
		for y in range(em.height):
			for x in range(em.width):
				i = GetIndex(x, y)
				if self.riverMap[i] > 0 and self.riverMap[i] < 5:
					river_source = True
					dlist = range(1,5)
					dlist.remove(self.riverMap[i])
					for dir in dlist:
						xx, yy = GetNeighbor(x, y, dir)
						ii = GetIndex(xx, yy)
						if ii >= 0 and self.riverMap[ii] == opp(dir):
							river_source = False
							break
					if river_source:
						if self.riverMap[i]==mc.N or self.riverMap[i]==mc.S:
							chkdir1 = mc.W
							chkdir2 = mc.E
						else:
							chkdir1 = mc.S
							chkdir2 = mc.N
						dir = self.riverMap[i]
						removed = False
						xx, yy = GetNeighbor(x, y, chkdir1)
						ii = GetIndex(xx, yy)
						if ii>=0 and self.riverMap[ii] == dir:
							self.riverMap[i] = mc.NR
							removed = True
							xn = x
							yn = y
							while True:
								xn, yn = GetNeighbor(xn, yn, dir)
								inn = GetIndex(xn, yn)
								xx, yy = GetNeighbor(xn, yn, chkdir1)
								ii = GetIndex(xx, yy)
								if inn>=0 and self.riverMap[inn] == dir and ii>=0 and self.riverMap[ii] == dir:
									self.riverMap[inn] = mc.NR
								else:
									break
						if not removed:
							dir = self.riverMap[i]
							removed = False
							xx, yy = GetNeighbor(x, y, chkdir2)
							ii = GetIndex(xx, yy)
							if ii>=0 and self.riverMap[ii] == dir:
								self.riverMap[i] = mc.NR
								removed = True
								xn = x
								yn = y
								while True:
									xn, yn = GetNeighbor(xn, yn, dir)
									inn = GetIndex(xn, yn)
									xx, yy = GetNeighbor(xn, yn, chkdir2)
									ii = GetIndex(xx, yy)
									if inn>=0 and self.riverMap[inn] == dir and ii>=0 and self.riverMap[ii] == dir:
										self.riverMap[inn] = mc.NR
									else:
										break
		# remove rivers ending at edge of map
		if not em.wrapX:
			for x in [0, em.width-1]:
				for y in range(em.height):
					i = GetIndex(x, y)
					if self.riverMap[i] > 0 and self.riverMap[i] < 5:
						print("edge river found: ",x,y)
						bID = self.basinID[i]
						for ii in range(0,em.length):
							if self.basinID[ii] == bID and self.riverMap[ii] != mc.NR:
								self.riverMap[ii] = mc.NR
		if not em.wrapY:
			for y in [0, em.height-1]:
				for x in range(em.width):
					i = GetIndex(x, y)
					if self.riverMap[i] > 0 and self.riverMap[i] < 5:
						print("edge river found: ",x,y)
						bID = self.basinID[i]
						for ii in range(0,em.length):
							if self.basinID[ii] == bID and self.riverMap[ii] != mc.NR:
								self.riverMap[ii] = mc.NR
		# remove orphaned rivers
		for y in range(em.height):
			for x in range(em.width):
				i = GetIndex(x, y)
				if self.riverMap[i] > 0 and self.riverMap[i] < 5:
					xx, yy = GetNeighbor(x, y, self.riverMap[i])
					ii = GetIndex(xx, yy)
					if ii >= 0 and self.riverMap[ii] == mc.NR:
						dir = self.riverMap[i]
						self.riverMap[i] = mc.NR
						rivList = list()
						dlist = range(1,5)
						dlist.remove(dir)
						for dir2 in dlist:
							xx, yy = GetNeighbor(x, y, dir2)
							ii = GetIndex(xx, yy)
							if ii >= 0 and self.riverMap[ii] == opp(dir2):
								self.riverMap[ii] = mc.NR
								rivList.append((xx,yy,dir2))
						while len(rivList)>0:
							xn,yn,dir = rivList[0]
							del rivList[0]
							dlist = range(1,5)
							dlist.remove(opp(dir))
							for dir2 in dlist:
								xx, yy = GetNeighbor(xn, yn, dir2)
								ii = GetIndex(xx, yy)
								if ii >= 0 and self.riverMap[ii] == opp(dir2):
									self.riverMap[ii] = mc.NR
									rivList.append((xx,yy,dir2))
		
	def cleanLake(self, x, y):
		i = GetIndex(x,y)
		if self.riverMap[i]==mc.S or self.riverMap[i]==mc.W:
			self.riverMap[i]=mc.L
		i = GetIndex(x-1,y)
		if self.riverMap[i]==mc.S or self.riverMap[i]==mc.E:
			self.riverMap[i]=mc.L
		i = GetIndex(x,y-1)
		if self.riverMap[i]==mc.N or self.riverMap[i]==mc.W:
			self.riverMap[i]=mc.L
		i = GetIndex(x-1,y-1)
		if self.riverMap[i]==mc.N or self.riverMap[i]==mc.E:
			self.riverMap[i]=mc.L
	
	def CurrentsCWcell(self, em, ymin, ymax):
		ycentre = int((ymin+ymax)/2.0)
		yrange = range(ymin,ymax)
		for y in range(ymin,ycentre):
			# BOTTOM: LEFT FLOWING (NEGATIVE X)
			x = [i for i in range(em.width)]
			x.reverse()
			S = (-1.0 + float(y-ymin)/float(ymax+1-ymin) * 2.0) * (1 - 2*abs(float(y)/em.height - 0.5)) # 1 to -1 linearly varies to 0 at poles
			while len(x):
				if em.IsBelowSeaLevel(x[0], y):
					i = self.OceanCurrentU.GetIndex(x[0], y)
					if em.IsBelowSeaLevel((x[0]-1)%em.width, y):
						Su = S
						Sv = 0
						self.OceanCurrentU.data[i] += Su
						del x[0]
						continue
					elif em.IsBelowSeaLevel((x[0]-1)%em.width, y+1):
						Su = S*0.707
						Sv = -S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]-1)%em.width
						yi = y+1
						dir = 4
						del x[0]
					elif em.IsBelowSeaLevel(x[0], y+1):
						Su = 0
						Sv = -S
						self.OceanCurrentV.data[i] += Sv
						xi = x[0]
						yi = y+1
						dir = 3
						del x[0]
					elif em.IsBelowSeaLevel((x[0]+1)%em.width, y+1):
						Su = -S*0.707
						Sv = -S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]+1)%em.width
						yi = y+1
						dir = 2
						del x[0]
					else:
						del x[0]
						continue
					while yi < ymax and dir > 1:
						i = self.OceanCurrentU.GetIndex(xi, yi)
						if self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir):
							Su = Su*mc.currentAttenuation
							Sv = Sv*mc.currentAttenuation
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir)
							if xi<0:
								break
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir-1):
							Su,Sv = self.VelocityTurn(Su, Sv, -1)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir-1)
							if xi<0:
								del x[0]
							dir = dir - 1
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir-2):
							Su,Sv = self.VelocityTurn(Su, Sv, -2)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir-2)
							if xi<0:
								del x[0]
							dir = dir - 2
							continue
						else:
							break
				else:
					del x[0]
					continue
		for y in range(ymax,ycentre+1,-1):
			# TOP: RIGHT FLOWING (POSITIVE X)
			x = range(em.width)
			S = (-1.0 + float(y-ymin)/float(ymax+1-ymin) * 2.0) * (1 - 2*abs(float(y)/em.height - 0.5)) # 1 to -1 linearly varies to 0 at poles
			xi = x[0]
			while len(x):
				if em.IsBelowSeaLevel(x[0], y):
					i = self.OceanCurrentU.GetIndex(x[0], y)
					if em.IsBelowSeaLevel((x[0]+1)%em.width, y):
						Su = S
						Sv = 0
						self.OceanCurrentU.data[i] += Su
						del x[0]
						continue
					elif em.IsBelowSeaLevel((x[0]+1)%em.width, y-1):
						Su = S*0.707
						Sv = -S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]+1)%em.width
						yi = y-1
						dir = 8
						del x[0]
					elif em.IsBelowSeaLevel(x[0], y-1):
						Su = 0
						Sv = -S
						self.OceanCurrentV.data[i] += Sv
						xi = x[0]
						yi = y-1
						dir = 7
						del x[0]
					elif em.IsBelowSeaLevel((x[0]-1)%em.width, y-1):
						Su = -S*0.707
						Sv = -S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]-1)%em.width
						yi = y-1
						dir = 6
						del x[0]
					else:
						del x[0]
						continue
					while yi<y and yi > ymin and dir > 5:
						i = self.OceanCurrentU.GetIndex(xi, yi)
						if self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir):
							Su = Su*mc.currentAttenuation
							Sv = Sv*mc.currentAttenuation
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir)
							if xi<0:
								del x[0]
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir-1):
							Su,Sv = self.VelocityTurn(Su, Sv, -1)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir-1)
							if xi<0:
								del x[0]
							dir = dir - 1
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir-2):
							Su,Sv = self.VelocityTurn(Su, Sv, -2)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir-2)
							if xi<0:
								del x[0]
							dir = dir - 2
							continue
						else:
							break
				else:
					del x[0]
					continue
	
	def CurrentsCCWcell(self, em, ymin, ymax):
		ycentre = int((ymin+ymax)/2.0)
		yrange = range(ymin,ymax)
		for y in range(ymin,ycentre):
			# BOTTOM: RIGHT FLOWING (POSITIVE X)
			x = range(em.width)
			S = (1.0 - float(y-ymin)/float(ymax+1-ymin) * 2.0) * (1 - 2*abs(float(y)/em.height - 0.5)) # 1 to -1 linearly varies to 0 at poles
			while len(x):
				if em.IsBelowSeaLevel(x[0], y):
					i = self.OceanCurrentU.GetIndex(x[0], y)
					if em.IsBelowSeaLevel((x[0]+1)%em.width, y):
						Su = S
						Sv = 0
						self.OceanCurrentU.data[i] += Su
						del x[0]
						continue
					elif em.IsBelowSeaLevel((x[0]+1)%em.width, y+1):
						Su = S*0.707
						Sv = S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]+1)%em.width
						yi = y+1
						dir = 2
						del x[0]
					elif em.IsBelowSeaLevel(x[0], y+1):
						Su = 0
						Sv = S
						self.OceanCurrentV.data[i] += Sv
						xi = x[0]
						yi = y+1
						dir = 3
						del x[0]
					elif em.IsBelowSeaLevel((x[0]-1)%em.width, y+1):
						Su = -S*0.707
						Sv = S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]-1)%em.width
						yi = y+1
						dir = 4
						del x[0]
					else:
						del x[0]
						continue
					while yi>y and yi < ymax and dir < 5:
						i = self.OceanCurrentU.GetIndex(xi, yi)
						if self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir):
							Su = Su*mc.currentAttenuation
							Sv = Sv*mc.currentAttenuation
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir)
							if xi<0:
								del x[0]
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir+1):
							Su,Sv = self.VelocityTurn(Su, Sv, 1)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir+1)
							if xi<0:
								del x[0]
							dir = dir + 1
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir+2):
							Su,Sv = self.VelocityTurn(Su, Sv, 2)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir+2)
							if xi<0:
								del x[0]
							dir = dir + 2
							continue
						else:
							break
				else:
					del x[0]
					continue
		for y in range(ymax,ycentre+1,-1):
			# TOP: LEFT FLOWING (NEGATIVE X)
			x = [i for i in range(em.width)]
			x.reverse()
			S = (1.0 - float(y-ymin)/float(ymax+1-ymin) * 2.0) * (1 - 2*abs(float(y)/em.height - 0.5)) # 1 to -1 linearly varies to 0 at poles
			xi = x[0]
			while len(x):
				if em.IsBelowSeaLevel(x[0], y):
					i = self.OceanCurrentU.GetIndex(x[0], y)
					if em.IsBelowSeaLevel((x[0]-1)%em.width, y):
						Su = S
						Sv = 0
						self.OceanCurrentU.data[i] += Su
						del x[0]
						continue
					elif em.IsBelowSeaLevel((x[0]-1)%em.width, y-1):
						Su = S*0.707
						Sv = S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]-1)%em.width
						yi = y-1
						dir = 6
						del x[0]
					elif em.IsBelowSeaLevel(x[0], y-1):
						Su = 0
						Sv = S
						self.OceanCurrentV.data[i] += Sv
						xi = x[0]
						yi = y-1
						dir = 7
						del x[0]
					elif em.IsBelowSeaLevel((x[0]+1)%em.width, y-1):
						Su = -S*0.707
						Sv = S*0.707
						self.OceanCurrentU.data[i] += Su
						self.OceanCurrentV.data[i] += Sv
						xi = (x[0]+1)%em.width
						yi = y-1
						dir = 8
						del x[0]
					else:
						del x[0]
						continue
					while yi<y and yi > ymin and dir < 9:
						i = self.OceanCurrentU.GetIndex(xi, yi)
						if self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir):
							Su = Su*mc.currentAttenuation
							Sv = Sv*mc.currentAttenuation
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir)
							if xi<0:
								del x[0]
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir+1):
							Su,Sv = self.VelocityTurn(Su, Sv, 1)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir+1)
							if xi<0:
								del x[0]
							dir = dir + 1
							continue
						elif self.NeighbourIsBelowSeaLevelDir(em, xi, yi, dir+2):
							Su,Sv = self.VelocityTurn(Su, Sv, 2)
							self.OceanCurrentU.data[i] += Su
							self.OceanCurrentV.data[i] += Sv
							xi,yi = self.GetNeighbourInDir(em, xi, yi, dir+2)
							if xi<0:
								del x[0]
							dir = dir + 2
							continue
						else:
							break
				else:
					del x[0]
					continue
	
	def NeighbourIsBelowSeaLevelDir(self, em, x, y, dir):
		dir = dir%8
		xx = x
		yy = y
		if dir == 1:
			xx = x+1
			yy = y
		elif dir == 2:
			xx = x+1
			yy = y+1
		elif dir == 3:
			xx = x
			yy = y+1
		elif dir == 4:
			xx = x-1
			yy = y+1
		elif dir == 5:
			xx = x-1
			yy = y
		elif dir == 6:
			xx = x-1
			yy = y-1
		elif dir == 7:
			xx = x
			yy = y-1
		elif dir == 8:
			xx = x+1
			yy = y-1
		else:
			return False
		if em.wrapX:
			xx = xx%em.width
		if em.wrapY:
			yy = yy%em.height
		return em.IsBelowSeaLevel(xx, yy)
	
	def GetNeighbourInDir(self, em, x, y, dir):
		dir = dir%8
		xx = x
		yy = y
		if dir == 1:
			xx = x+1
			yy = y
		elif dir == 2:
			xx = x+1
			yy = y+1
		elif dir == 3:
			xx = x
			yy = y+1
		elif dir == 4:
			xx = x-1
			yy = y+1
		elif dir == 5:
			xx = x-1
			yy = y
		elif dir == 6:
			xx = x-1
			yy = y-1
		elif dir == 7:
			xx = x
			yy = y-1
		elif dir == 8:
			xx = x+1
			yy = y-1
		else:
			return x,y
		if em.wrapX:
			xx = xx%em.width
		if em.wrapY:
			yy = yy%em.height
		if not em.wrapX and ( xx<0 or xx>=em.width ):
			return -1,-1
		elif not em.wrapY and ( yy<0 or yy>=em.height ):
			return -1,-1
		else:
			return xx, yy
	
	def VelocityTurn(self, Su, Sv, angle):
		# angle: 1 = 45deg, 2 = 90 deg, 3 = 135 deg
		S = math.sqrt(Su**2 + Sv**2)
		ang = math.atan2(Sv,Su)
		if angle == 1:
			fac = mc.currentAttenuation
			ang += math.radians(45)
		elif angle == 2:
			fac = mc.currentAttenuation
			ang += math.radians(90)
		elif angle == 3:
			fac = mc.currentAttenuation
			ang += math.radians(135)
		if angle == -1:
			fac = mc.currentAttenuation
			ang -= math.radians(45)
		elif angle == -2:
			fac = mc.currentAttenuation
			ang -= math.radians(90)
		elif angle == -3:
			fac = mc.currentAttenuation
			ang -= math.radians(135)
		Su = fac * S * math.cos(ang)
		Sv = fac * S * math.sin(ang)
		return Su,Sv
	
	def NeighbourIsPeak(self, em, x, y, dir):
		dir = dir%8
		xx = x
		yy = y
		if dir == 1:
			xx = x+1
			yy = y
		elif dir == 2:
			xx = x+1
			yy = y+1
		elif dir == 3:
			xx = x
			yy = y+1
		elif dir == 4:
			xx = x-1
			yy = y+1
		elif dir == 5:
			xx = x-1
			yy = y
		elif dir == 6:
			xx = x-1
			yy = y-1
		elif dir == 7:
			xx = x
			yy = y-1
		elif dir == 8:
			xx = x+1
			yy = y-1
		else:
			return False
		if em.wrapX:
			xx = xx%em.width
		if em.wrapY:
			yy = yy%em.height
		i = self.WindU.GetIndex(xx,yy)
		return tm.pData[i] == mc.PEAK
	
	def SmoothCurrentMap(self, em, ymin, ymax, N):
		for n in range(N):
			for y in range(ymin+1,ymax):
				for x in range(em.width):
					if em.IsBelowSeaLevel(x, y):
						i = self.OceanCurrentU.GetIndex(x, y)
						sumU = self.OceanCurrentU.data[i]
						sumV = self.OceanCurrentV.data[i]
						n = 1.0
						for dir in range(1,9):
							if self.NeighbourIsBelowSeaLevelDir(em, x, y, dir):
								xx,yy = self.GetNeighbourInDir(em, x, y, dir)
								if xx>=0:
									ii = self.OceanCurrentU.GetIndex(xx, yy)
									sumU += self.OceanCurrentU.data[ii]
									sumV += self.OceanCurrentV.data[ii]
									n += 1.0
						self.OceanCurrentU.data[i] = sumU/n
						self.OceanCurrentV.data[i] = sumV/n
	
	def SmoothWindMap(self, em, N):
		for n in range(N):
			for y in range(em.height):
				for x in range(em.width):
					i = self.WindU.GetIndex(x,y)
					if tm.pData[i] != mc.PEAK:
						sumU = self.WindU.data[i]
						sumV = self.WindV.data[i]
						n = 1.0
						for dir in range(1,9):
							if not self.NeighbourIsPeak(em, x, y, dir):
								xx,yy = self.GetNeighbourInDir(em, x, y, dir)
								if xx>=0:
									ii = self.WindU.GetIndex(xx, yy)
									sumU += self.WindU.data[ii]
									sumV += self.WindV.data[ii]
									n += 1.0
						self.WindU.data[i] = sumU/n
						self.WindV.data[i] = sumV/n
		
	def SmoothTemperature(self, em, radius):
		dataCopy = self.TemperatureMap.data[:]
		for y in range(em.height):
			for x in range(em.width):
				i = self.TemperatureMap.GetIndex(x, y)
				if not(em.IsBelowSeaLevel(x,y)):
					dataCopy[i] = self.TemperatureMap.GetAverageInHex(x, y, radius)
		self.TemperatureMap.data = dataCopy[:]
		
	def SmoothRain(self, em, radius):
		dataCopy = self.RainfallMap.data[:]
		for y in range(em.height):
			for x in range(em.width):
				i = self.RainfallMap.GetIndex(x, y)
				if tm.pData[i] != mc.PEAK and not(em.IsBelowSeaLevel(x,y)):
					dataCopy[i] = self.GetAverageInHexRain(x, y, radius)
		self.RainfallMap.data = dataCopy[:]

	def GetAverageInHexRain(self, x, y, radius):
		list = self.getCirclePointsRain(x, y, radius)
		if len(list)>0:
			avg = 0.0
			for n in range(len(list)):
				hex = list[n]
				i = self.RainfallMap.GetIndex(hex.x, hex.y)
				avg = avg + self.RainfallMap.data[i]
			avg = avg / len(list)
		else:
			i = self.RainfallMap.GetIndex(x, y)
			avg = self.RainfallMap.data[i]
		return avg
	
	def getCirclePointsRain(self, xCenter, yCenter, radius):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		circlePointList = list()
		circlePointList.append(CirclePoint(xCenter, yCenter))
		for rx in range(-radius,radius+1):
			x = xCenter+rx
			if self.RainfallMap.wrapX:
				x = x%self.RainfallMap.width
			else:
				if x<0 or x>=self.RainfallMap.width:
					continue
			for ry in range(-radius,radius+1):
				y = yCenter+ry
				if self.RainfallMap.wrapY:
					y = y%self.RainfallMap.height
				else:
					if y<0 or y>=self.RainfallMap.height:
						continue
				i = self.RainfallMap.GetIndex(x, y)
				if round(math.sqrt(rx**2+ry**2)) <= radius and tm.pData[i] != mc.PEAK and not(em.IsBelowSeaLevel(x,y)):
					circlePointList.append(CirclePoint(xCenter+x, yCenter+y))
		return circlePointList

cs = ClimateMapS()

##############################################################################
## PW2 Climate System
##############################################################################

class ClimateMap2:
	def __init__(self):
		return


	def CreateClimateMaps(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		summerSunMap        = array('d')
		winterSunMap        = array('d')
		self.summerTempsMap = array('d')
		self.winterTempsMap = array('d')
		self.moistureMap    = array('d')
		self.TemperatureMap = FloatMap()
		self.RainfallMap    = FloatMap()
		self.initializeTempMap(summerSunMap,  mc.tropicsLatitude)
		self.initializeTempMap(winterSunMap, -mc.tropicsLatitude)
		self.TemperatureMap.initialize(em.width, em.height, em.wrapX, em.wrapY)
		self.RainfallMap.initialize(em.width,    em.height, em.wrapX, em.wrapY)
		#smooth both sun maps into the temp maps
		for y in range(em.height):
			for x in range(em.width):
				contributers = 0
				summerAvg    = 0
				winterAvg    = 0
				i = GetHmIndex(x, y)
				for yy in range(y - mc.filterSize / 2, y + mc.filterSize / 2 + 1, 1):
					for xx in range(x - mc.filterSize / 2, x + mc.filterSize / 2 + 1, 1):
						ii = GetHmIndex(xx, yy)
						if ii >= 0:
							contributers += 1
							summerAvg += summerSunMap[ii]
							winterAvg += winterSunMap[ii]
				summerAvg = summerAvg / float(contributers)
				winterAvg = winterAvg / float(contributers)
				self.summerTempsMap.append(summerAvg)
				self.winterTempsMap.append(winterAvg)
		#create average temp map
		for y in range(em.height):
			for x in range(em.width):
				i = GetHmIndex(x, y)
				#average summer and winter
				avgTemp = (self.summerTempsMap[i] + self.winterTempsMap[i]) / 2.0
				#cool map for altitude
				self.TemperatureMap.data[i] = avgTemp * (1.0 - pow(em.GetAltitudeAboveSeaLevel(x, y), mc.temperatureLossCurve) * mc.heatLostAtOne)
		#init moisture and rain maps
		for i in range(em.length):
			self.moistureMap.append(0.0)
			self.RainfallMap.data[i] = 0.0
		#create sortable plot list for summer monsoon rains
		temperatureList = list()
		for y in range(em.height):
			for x in range(em.width):
				i = GetHmIndex(x, y)
				rainPlot = RainPlot(x, y, self.summerTempsMap[i], 0)
				temperatureList.append(rainPlot)
		#sort by temperature, coldest first
		temperatureList.sort(lambda x, y:cmp(x.order, y.order))
		#Drop summer monsoon rains
		self.dropRain(temperatureList, self.summerTempsMap, False, None)
		#clear moisture map
		for i in range(em.length):
			self.moistureMap[i] = 0.0
		#create sortable plot list for winter monsoon rains
		temperatureList = list()
		for y in range(em.height):
			for x in range(em.width):
				i = GetHmIndex(x, y)
				rainPlot = RainPlot(x, y, self.winterTempsMap[i], 0)
				temperatureList.append(rainPlot)
		#sort by temperature, coldest first
		temperatureList.sort(lambda x, y:cmp(x.order, y.order))
		#Drop winter monsoon rains
		self.dropRain(temperatureList, self.winterTempsMap, False, None)
		#clear moisture map
		for i in range(em.length):
			self.moistureMap[i] = 0.0
		#set up WindZones class
		wz = WindZones(em.height, mc.topLatitude, mc.bottomLatitude)
		#create ordered list for geostrophic rain
		orderList = list()
		for zone in range(6):
			topY    = wz.GetYFromZone(zone, True)
			bottomY = wz.GetYFromZone(zone, False)
			if topY == -1 and bottomY == -1:
				continue #This wind zone is not represented on this map at all so skip it
			if topY == -1: #top off map edge
				topY = em.height - 1
			if bottomY == -1:
				bottomY = 0
			dx, dy = wz.GetWindDirectionsInZone(zone)
			if dy < 0:
				yStart = topY
				yStop  = bottomY - 1
			else:
				yStart = bottomY
				yStop  = topY + 1
			if dx < 0:
				xStart = em.width - 1
				xStop  = -1
			else:
				xStart = 0
				xStop  = em.width
			order = 0.0
			for y in range(yStart, yStop, dy):
				for x in range(xStart, xStop, dx):
					rainPlot = RainPlot(x, y, order, abs(yStop - y))
					orderList.append(rainPlot)
					order += 1.0
		#Sort order list
		orderList.sort(lambda x, y:cmp(x.order, y.order))
		#drop geostrophic rain
		self.dropRain(orderList, self.TemperatureMap.data, True, wz)
		NormalizeMap(self.RainfallMap.data, em.width, em.height)


	def dropRain(self, plotList, tempMap, bGeostrophic, windZones):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		countRemaining = len(plotList)
		bDebug = False
		for plot in plotList:
			i = GetHmIndex(plot.x, plot.y)
			#First collect moisture from sea
			if em.IsBelowSeaLevel(plot.x, plot.y):
				self.moistureMap[i] += tempMap[i]
			nList = list()
			if bGeostrophic:
				#make list of neighbors in geostrophic zone, even if off map
				zone = windZones.GetZone(plot.y)
				dx, dy = windZones.GetWindDirectionsInZone(zone)
				nList.append((plot.x, plot.y + dy))
				nList.append((plot.x + dx, plot.y))
				nList.append((plot.x + dx, plot.y + dy))
			else:
				#make list of neighbors with higher temp
				for direction in range(1, 9):
					xx, yy = GetNeighbor(plot.x, plot.y, direction)
					ii = GetHmIndex(xx, yy)
					if ii >= 0 and tempMap[i] <= tempMap[ii]:
						nList.append((xx, yy))
				#divide moisture by number of neighbors for distribution
				if len(nList) == 0:
					continue #dead end, dump appropriate rain
			moisturePerNeighbor = self.moistureMap[i] / float(len(nList))
			if bGeostrophic:
				geostrophicFactor = mc.geostrophicFactor
			else:
				geostrophicFactor = 1.0
			for xx, yy in nList:
				#Get the rain cost to enter this plot. Cost is
				#percentage of present moisture available for this
				#neighbor
				if bGeostrophic:
					cost = self.getRainCost(plot.x, plot.y, xx, yy, plot.uplift)
				else:
					cost = self.getRainCost(plot.x, plot.y, xx, yy, countRemaining / mc.monsoonUplift)
				#Convert moisture into rain
				#self.moistureMap[i] -= cost * moisturePerNeighbor (this line is unecessary actually, we are finished with moisture map for this plot) 
				self.RainfallMap.data[i] += cost * moisturePerNeighbor * geostrophicFactor #geostrophicFactor is not involved with moisture, only to weigh against monsoons
				#send remaining moisture to neighbor
				ii = GetHmIndex(xx, yy)
				if ii >= 0:
					self.moistureMap[ii] += moisturePerNeighbor - (cost * moisturePerNeighbor)
			countRemaining -= 1


	def getRainCost(self, x1, y1, x2, y2, distanceToUplift):
		cost = mc.minimumRainCost
		cRange = 1.0 - cost #We don't want to go over 1.0 so the range is reduced
		upliftCost = (1.0 / (float(distanceToUplift) + 1.0)) * cRange
		i  = GetHmIndex(x1, y1)
		ii = GetHmIndex(x2, y2)
		cost += max((self.TemperatureMap.data[ii] - self.TemperatureMap.data[i]) * 2.0 * cRange, upliftCost)
		return cost


	def initializeTempMap(self, tempMap, tropic):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		for y in range(em.height):
			for x in range(em.width):
				tempMap.append(self.getInitialTemp(x, y, tropic))


	def getInitialTemp(self, x, y, tropic):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		i = GetHmIndex(x, y)
		lat = em.GetLatitudeForY(y)
		latRange = 90.0 + abs(tropic)
		latDifference = abs(float(lat - tropic))
		if em.data[i] >= em.seaLevelThreshold:
			tempPerLatChange = 1.0 / latRange
			temp = 1.0 - (tempPerLatChange * latDifference)
		else:
			tempPerLatChange = (1.0 - (2.0 * mc.oceanTempClamp)) / latRange
			temp = 1.0 - mc.oceanTempClamp - (tempPerLatChange * latDifference)
		return temp

class RainPlot:
	def __init__(self, x, y, order, uplift):
		self.x = x
		self.y = y
		self.order  = order
		self.uplift = uplift

class WindZones:
	def __init__(self, height, topLat, botLat):
		self.NPOLAR     = 0
		self.NTEMPERATE = 1
		self.NEQUATOR   = 2
		self.SEQUATOR   = 3
		self.STEMPERATE = 4
		self.SPOLAR     = 5
		self.NOZONE     = 99
		self.height = height
		self.topLat = topLat
		self.botLat = botLat


	def GetZone(self, y):
		if y < 0 or y >= self.height:
			return self.NOZONE
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		lat = em.GetLatitudeForY(y)
		if lat >= mc.polarFrontLatitude:
			return self.NPOLAR
		elif lat >= mc.horseLatitude:
			return self.NTEMPERATE
		elif lat >= 0:
			return self.NEQUATOR
		elif lat >= -mc.horseLatitude:
			return self.SEQUATOR
		elif lat >= -mc.polarFrontLatitude:
			return self.STEMPERATE
		else:
			return self.SPOLAR


	def GetZoneName(self, zone):
		if zone == self.NPOLAR:
			return "NPOLAR"
		elif zone == self.NTEMPERATE:
			return "NTEMPERATE"
		elif zone == self.NEQUATOR:
			return "NEQUATOR"
		elif zone == self.SEQUATOR:
			return "SEQUATOR"
		elif zone == self.STEMPERATE:
			return "STEMPERATE"
		else:
			return "SPOLAR"


	def GetYFromZone(self, zone, bTop):
		if bTop:
			for y in range(self.height - 1, -1, -1):
				if zone == self.GetZone(y):
					return y
		else:
			for y in range(self.height):
				if zone == self.GetZone(y):
					return y
		return -1


	def GetZoneSize(self):
		latitudeRange = self.topLat - self.botLat
		degreesPerDY = float(latitudeRange) / float(self.height)
		size = 30.0 / degreesPerDY
		return size


	def GetWindDirections(self, y):
		z = self.GetZone(y)
		return self.GetWindDirectionsInZone(z)


	def GetWindDirectionsInZone(self, z):
		#get x,y directions
		if z == self.NPOLAR:
			return (-1, -1)
		elif z == self.NTEMPERATE:
			return (1,  1)
		elif z == self.NEQUATOR:
			return (-1, -1)
		elif z == self.SEQUATOR:
			return (-1, 1)
		elif z == self.STEMPERATE:
			return (1,  -1)
		elif z == self.SPOLAR:
			return (-1, 1)
		return (0, 0)

c2 = ClimateMap2()


################################################################################
## PW2/PW3 Global Functions
################################################################################

def errorPopUp(message):
	gc = CyGlobalContext()
	iPlayerNum = 0
	for iPlayer in range(gc.getMAX_PLAYERS()):
		player = gc.getPlayer(iPlayer)
		if player.isAlive():
			iPlayerNum = iPlayerNum + 1
			if player.isHuman():
				text = message + "\n\n" + mc.optionsString + "\n" + PRand.seedString
				popupInfo = CyPopupInfo()
				popupInfo.setButtonPopupType(ButtonPopupTypes.BUTTONPOPUP_PYTHON)
				popupInfo.setText(text)
				popupInfo.setOnClickedPythonCallback("")
				popupInfo.addPythonButton("Ok", "")
				popupInfo.addPopup(iPlayer)

def GetIndex(x, y):
	if mc.WrapX:
		xx = x % mc.width
	elif x < 0 or x >= mc.width:
		return -1
	else:
		xx = x
	if mc.WrapY:
		yy = y % mc.height
	elif y < 0 or y >= mc.height:
		return -1
	else:
		yy = y
	return yy * mc.width + xx

def GetHmIndex(x, y):
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	if mc.WrapX:
		xx = x % em.width
	elif x < 0 or x >= em.width:
		return -1
	else:
		xx = x
	if mc.WrapY:
		yy = y % em.height
	elif y < 0 or y >= em.height:
		return -1
	else:
		yy = y
	return yy * em.width + xx

def GetIndexGeneral(x, y, width, height):
	if mc.WrapX:
		xx = x % width
	elif x < 0 or x >= width:
		return -1
	else:
		xx = x
	if mc.WrapY:
		yy = y % height
	elif y < 0 or y >= height:
		return -1
	else:
		yy = y
	return yy * width + xx

def NormalizeMap(fMap, width, height):
	maxAlt = 0.0
	minAlt = 0.0
	for y in range(height):
		for x in range(width):
			plot = fMap[GetIndexGeneral(x, y, width, height)]
			if plot > maxAlt:
				maxAlt = plot
			elif plot < minAlt:
				minAlt = plot
	if minAlt != 0.0:
		for y in range(height):
			for x in range(width):
				fMap[GetIndexGeneral(x, y, width, height)] -= minAlt
		maxAlt -= minAlt
	scaler = 1.0 / maxAlt
	for y in range(height):
		for x in range(width):
			fMap[GetIndexGeneral(x, y, width, height)] = fMap[GetIndexGeneral(x, y, width, height)] * scaler

def GetWeight(x, y, xx, yy, xScale, yScale):
	xWeight = 1.0
	if float(xx) < x * xScale:
		xWeight = 1.0 - ((x * xScale) - float(xx))
	elif float(xx + 1) > (x + 1) * xScale:
		xWeight = ((x + 1) * xScale) - float(xx)
	yWeight = 1.0
	if float(yy) < y * yScale:
		yWeight = 1.0 - ((y * yScale) - float(yy))
	elif float(yy + 1) > (y + 1) * yScale:
		yWeight = ((y + 1) * yScale) - float(yy)
	return xWeight * yWeight

def ShrinkMaps():
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	if mc.ClimateSystem == 0:
		cm = cs
	elif mc.ClimateSystem == 1:
		cm = c3
	else:
		cm = c2
	em.data                = CropMap(em.data)
	cm.TemperatureMap.data = CropMap(cm.TemperatureMap.data)
	cm.RainfallMap.data    = CropMap(cm.RainfallMap.data)
	mc.hmWidth  = mc.hmWidth  - mc.westCrop  - mc.eastCrop
	mc.hmHeight = mc.hmHeight - mc.northCrop - mc.southCrop
	newHeightMap      = ShrinkMap(em.data,                mc.hmWidth, mc.hmHeight, mc.width, mc.height)
	newTemperatureMap = ShrinkMap(cm.TemperatureMap.data, mc.hmWidth, mc.hmHeight, mc.width, mc.height)
	newRainfallMap    = ShrinkMap(cm.RainfallMap.data,    mc.hmWidth, mc.hmHeight, mc.width, mc.height)
	em.width                 = mc.width
	em.height                = mc.height
	em.length                = mc.width * mc.height
	cm.TemperatureMap.width  = mc.width
	cm.TemperatureMap.height = mc.height
	cm.TemperatureMap.length = mc.width * mc.height
	cm.RainfallMap.width     = mc.width
	cm.RainfallMap.height    = mc.height
	cm.RainfallMap.length    = mc.width * mc.height
	em.data                = array('d')
	cm.TemperatureMap.data = array('d')
	cm.RainfallMap.data    = array('d')
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndexGeneral(x, y, mc.width, mc.height)
			if i >= 0:
				em.data.append(newHeightMap[i])
				cm.TemperatureMap.data.append(newTemperatureMap[i])
				cm.RainfallMap.data.append(newRainfallMap[i])
			else:
				em.data.append(em.coastLevelThreshold - 0.000001)
				cm.TemperatureMap.data.append(0.0)
				cm.RainfallMap.data.append(0.0)
	#Smooth coasts so there are fewer hills on coast
	# for y in range(mc.height):
		# for x in range(mc.width):
			# i = GetIndex(x, y)
			# if em.data[i] < em.seaLevelThreshold:
				# em.data[i] = em.seaLevelThreshold - 0.000001
	#smaller lakes need to be filled in again because the map
	#shrinker sometimes creates lakes.
	am = AreaMap(mc.width, mc.height, True, True)
	am.defineAreas(isWaterMatch)
	oceanID = am.getOceanID()
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if em.data[i] < em.seaLevelThreshold and am.data[i] != oceanID:
				#check the size of this body of water, if too small, change to land
				for a in am.areaList:
					if a.ID == am.data[i] and a.size < mc.minInlandSeaSize:
						em.data[i] = em.seaLevelThreshold

def CropMap(theMap):
	newMap = array('d')
	for y in range(mc.hmHeight):
		if y < mc.southCrop or y >= mc.hmHeight - mc.northCrop:
			continue
		for x in range(mc.hmWidth):
			if x < mc.westCrop or x >= mc.hmWidth - mc.eastCrop:
				continue
			i = GetHmIndex(x, y)
			newMap.append(theMap[i])
	return newMap

def ShrinkMap(largeMap, lWidth, lHeight, sWidth, sHeight):
	smallMap = array('d')
	yScale = float(lHeight) / float(sHeight)
	xScale = float(lWidth)  / float(sWidth)
	for y in range(sHeight):
		for x in range(sWidth):
			weights      = 0.0
			contributors = 0.0
			yyStart = int(y * yScale)
			yyStop = int((y + 1) * yScale)
			if yyStop < ((y + 1) * yScale):
				yyStop += 1
			for yy in range(yyStart, yyStop):
				xxStart = int(x * xScale)
				xxStop = int((x + 1) * xScale)
				if xxStop < ((x + 1) * xScale):
					xxStop += 1
				for xx in range(xxStart, xxStop):
					weight = GetWeight(x, y, xx, yy, xScale, yScale)
					i = yy * lWidth + xx
					contributor = largeMap[i]
					weights += weight
					contributors += weight * contributor
			smallMap.append(contributors / weights)
	return smallMap

def AngleDifference(a1, a2):
	diff = a1 - a2
	while(diff < -180.0):
		diff += 360.0
	while(diff > 180.0):
		diff -= 360.0
	return diff

def AppendUnique(theList, newItem):
	if not IsInList(theList,newItem):
		theList.append(newItem)

def IsInList(theList, newItem):
	itemFound = False
	for item in theList:
		if item == newItem:
			itemFound = True
			break
	return itemFound

def DeleteFromList(theList, oldItem):
	for n in range(len(theList)):
		if theList[n] == oldItem:
			del theList[n]
			break

def ShuffleList(theList):
	if mc.UsePythonRandom:
		shuffled = list(theList)
		shuffle(shuffled)
		return shuffled
	else:
		preshuffle = list()
		shuffled   = list()
		numElements = len(theList)
		for i in range(numElements):
			preshuffle.append(theList[i])
		for i in range(numElements):
				n = PRand.randint(0, len(preshuffle) - 1)
				shuffled.append(preshuffle[n])
				del preshuffle[n]
		return shuffled

def GetInfoType(string):
	cgc = CyGlobalContext()
	return cgc.getInfoTypeForString(string)

def GetDistance(x, y, dx, dy):
	distance = math.sqrt(abs((float(x - dx) * float(x - dx)) + (float(y - dy) * float(y - dy))))
	return distance

def GetOppositeDirection(direction):
	opposite = mc.L
	if direction == mc.N:
		opposite = mc.S
	elif direction == mc.S:
		opposite = mc.N
	elif direction == mc.E:
		opposite = mc.W
	elif direction == mc.W:
		opposite = mc.E
	elif direction == mc.NW:
		opposite = mc.SE
	elif direction == mc.SE:
		opposite = mc.NW
	elif direction == mc.SW:
		opposite = mc.NE
	elif direction == mc.NE:
		opposite = mc.SW
	return opposite

def GetNeighbor(x, y, direction):
	if direction == mc.L:
		return x, y
	elif direction == mc.N:
		return x, y + 1
	elif direction == mc.S:
		return x, y - 1
	elif direction == mc.E:
		return x + 1, y
	elif direction == mc.W:
		return x - 1, y
	elif direction == mc.NE:
		return x + 1, y + 1
	elif direction == mc.NW:
		return x - 1, y + 1
	elif direction == mc.SE:
		return x + 1, y - 1
	elif direction == mc.SW:
		return x - 1, y - 1
	return -1, -1

def FindThresholdFromPercent(map, length, percent, greaterThan):
	percentage = percent * 100.0
	if greaterThan:
		percentage = 100.0 - percentage
	if percentage >= 100.0:
		return  1.01 #whole map
	elif percentage <= 0.0:
		return -0.01 #none of the map
	mapList = []
	for i in range(length):
		mapList.append(map[i])
	mapList.sort(lambda a, b: cmp(a, b))
	threshIndex = math.floor(((len(mapList) - 1.0) * percentage) / 100.0)
	return mapList[int(threshIndex)]

def FindValueFromPercent(map, length, percent, greaterThan):
	##This function is a general purpose value tuner. It finds a value that will be greater
	##than or less than the desired percent of a whole map within a given tolerance. Map values
	##should be between 0 and 1. To exclude parts of the map, set them to value 0.0
	# schramm: this function was taking a lot of map generation time. I tried to speed it up a bit:
	if length < 3:
		if greaterThan:
			return 1.0
		else:
			return 0.0
	map2 = [i for i in map if i != 0]
	map2.sort()
	length_new = len(map2)
	if greaterThan:
		idx = int( min(length_new-1,max(0, math.floor( float(length_new) * (1-percent) ) - 1)) )
	else:
		idx = int( min(length_new-1,max(0, math.floor( float(length_new) * percent ) - 1)) )
	if idx == 0:
		threshold = map2[idx]
	elif idx == length-1:
		threshold = map2[idx]
	else:
		threshold = (map2[idx] + map2[idx+1]) / 2.0
	return threshold

def isWaterMatch(x, y):
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	return em.IsBelowSeaLevel(x, y)

def isDeepWaterMatch(x, y):
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	if not em.IsBelowCoastLevel(x, y):
		return False
	# plot = CyMap().plot(x, y)
	# if plot.isImpassable():
		# return True
	i = GetIndex(x, y)
	for direction in range(1, 9):
		xx, yy = GetNeighbor(x, y, direction)
		ii = GetIndex(xx, yy)
		if ii >= 0 and not em.IsBelowCoastLevel(xx, yy):
			return False
	return True

def isPeakWaterMatch(x, y):
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	return em.IsBelowSeaLevel(x, y) or (tm.pData[GetIndex(x, y)] == mc.PEAK)

def isHmWaterMatch(x, y):
	i = GetHmIndex(x, y)
	if pb.distanceMap[i] > mc.minimumMeteorSize / 2:
		return True
	return False
	
def listMode(List):
    counter = 0
    num = List[0]
     
    for i in List:
        curr_frequency = List.count(i)
        if(curr_frequency> counter):
            counter = curr_frequency
            num = i
 
    return num

################################################################################

class TerrainMap:
	def __init__(self):
		return


	def initialize(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		self.dData = []
		self.pData = []
		self.tData = []
		for i in range(em.length):
			self.dData.append(0.0)
			self.pData.append(mc.WATER)
			self.tData.append(mc.OCEAN)


	def GeneratePlotMap(self):
		print "-------------------"
		print "Generating Plot Map"
		print "-------------------"
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		#create height difference map to allow for tuning
		#I tried using a deviation from surrounding average altitude
		#to determine hills and peaks but I didn't like the
		#results. Therefore I an using lowest neighbor
		for y in range(mc.height):
			for x in range(mc.width):
				i = em.GetIndex(x, y)
				if mc.HillPeakStyle == 1:
					self.dData[i] = em.data[i]
				else:
					# myAlt = em.data[i]
					# minAlt = 1.0
					# for direction in range(1, 9):
						# xx, yy = GetNeighbor(x, y, direction)
						# ii = em.GetIndex(xx, yy)
						# if ii >= 0 and em.data[ii] < minAlt:
							# minAlt = em.data[ii]
					maxDiff = 0.0
					if em.data[i] > em.seaLevelThreshold:
						for direction in range(1, 5):
							xx, yy = GetNeighbor(x, y, direction)
							ii = em.GetIndex(xx, yy)
							if ii >= 0:
								maxDiff = max(maxDiff,em.data[i] - max(em.seaLevelThreshold,em.data[ii]))
					self.dData[i] = maxDiff
		NormalizeMap(self.dData, mc.width, mc.height)
		landMap = []
		landTiles = []
		landLength = 0
		for i in range(em.length):
			landMap.append(0.0)
		#zero out water tiles so percent is percent of land
		for y in range(mc.height):
			for x in range(mc.width):
				i = em.GetIndex(x, y)
				if not em.data[i] < em.seaLevelThreshold:
					landMap[i] = self.dData[i]
					landTiles.append(self.dData[i])
					landLength += 1
		hillHeight = FindValueFromPercent(landTiles, landLength, mc.HillPercent, True)
		peakHeight = FindValueFromPercent(landTiles, landLength, mc.PeakPercent, True)
		for y in range(mc.height):
			for x in range(mc.width):
				i = em.GetIndex(x, y)
				if em.data[i] < em.seaLevelThreshold:
					self.pData[i] = mc.WATER
				elif landMap[i] < hillHeight:
					self.pData[i] = mc.LAND
				elif landMap[i] < peakHeight:
					self.pData[i] = mc.HILLS
				else:
					self.pData[i] = mc.PEAK
		#break up large clusters of hills and peaks
		ilist = range(em.length)
		shuffle(ilist)
		for i in ilist:
			x,y = em.GetXYFromIndex(i)
			hlist = list()
			peakCount = 0
			for direction in range(1, 9):
				xx, yy = GetNeighbor(x, y, direction)
				ii = em.GetIndex(xx, yy)
				if ii >= 0:
					if self.pData[ii] == mc.PEAK:
						hlist.append([ii,em.data[ii]])
						peakCount += 1
			if peakCount>6:
				hlist = sorted(hlist, key = lambda x: x[1])
				self.pData[hlist[0][0]] = mc.HILLS
				self.pData[hlist[1][0]] = mc.HILLS
			hillCount = 0
			hlist = list()
			for direction in range(1, 9):
				xx, yy = GetNeighbor(x, y, direction)
				ii = em.GetIndex(xx, yy)
				if ii >= 0:
					if self.pData[ii] == mc.HILLS:
						hlist.append([ii,em.data[ii]])
						hillCount += 1
			if hillCount>6:
				hlist = sorted(hlist, key = lambda x: x[1])
				self.pData[hlist[0][0]] = mc.LAND
				self.pData[hlist[1][0]] = mc.LAND
		#change peak islands to hills
		ilist = range(em.length)
		# shuffle(ilist)
		for i in ilist:
			if self.pData[i] == mc.PEAK:
				x,y = em.GetXYFromIndex(i)
				allWater = True
				for direction in range(1, 9):
					xx, yy = GetNeighbor(x, y, direction)
					ii = em.GetIndex(xx, yy)
					if ii >= 0 and (self.pData[ii] == mc.LAND or self.pData[ii] == mc.HILLS):
						allWater = False
						break
				if allWater:
					self.pData[i] = mc.HILLS
		# for i in ShuffleList(range(em.length)):
			# x = i%em.width
			# y = int(i/em.width)
			# allPeaks = True
			# hlist = list()
			# for direction in range(1, 9):
				# xx, yy = GetNeighbor(x, y, direction)
				# ii = em.GetIndex(xx, yy)
				# if ii >= 0:
					# hlist.append([ii,em.data[ii]])
					# if self.pData[ii] != mc.PEAK:
						# allPeaks = False
						# break
			# if allPeaks:
				# hlist = sorted(hlist, key = lambda x: x[1])
				# self.pData[hlist[0][0]] = mc.HILLS
			# allHills = True
			# hlist = list()
			# for direction in range(1, 9):
				# xx, yy = GetNeighbor(x, y, direction)
				# ii = em.GetIndex(xx, yy)
				# if ii >= 0:
					# hlist.append([ii,em.data[ii]])
					# if self.pData[ii] != mc.HILLS:
						# allHills = False
						# break
			# if allHills:
				# hlist = sorted(hlist, key = lambda x: x[1])
				# self.pData[hlist[0][0]] = mc.LAND


	def GenerateTerrainMap(self):
		print "----------------------"
		print "Generating Terrain Map"
		print "----------------------"
		gc = CyGlobalContext()
		mmap = gc.getMap()
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		if mc.ClimateSystem == 0:
			cm = cs
		elif mc.ClimateSystem == 1:
			cm = c3
		else:
			cm = c2
		#Find minimum rainfall on land
		minRain = 10.0
		for i in range(em.length):
			if self.pData[i] != mc.WATER:
				if cm.RainfallMap.data[i] < minRain:
					minRain = cm.RainfallMap.data[i]
		#zero water tiles to obtain percent of land
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if em.IsBelowSeaLevel(x, y):
					cm.RainfallMap.data[i] = 0.0
		#LM - Rewritten to use threshold values with Desert and Plains, and to exclude Peaks
		#from the percent coverage calculations since their terrain types don't actually matter.
		#(You could end up wasting most of your Ice tiles under polar mountain ranges and not
		#have very many on the map, for example.)
		landTiles   = []
		landLength  = 0
		waterTiles  = []
		waterLength = 0
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				# if self.pData[i] != mc.WATER and self.pData[i] != mc.PEAK:
					# landTiles.append(cm.TemperatureMap.data[i])
					# landLength += 1
				if self.pData[i] == mc.WATER:
					waterTiles.append(em.data[i])
				elif self.pData[i] != mc.PEAK:
					landTiles.append(cm.TemperatureMap.data[i])
					landLength += 1

		#################################################
		## MongooseMod 4.1 BEGIN
		#################################################

		print "Cold"
		iceTemp         = FindValueFromPercent(landTiles, landLength, mc.IcePercent,        False)
		self.tundraTemp = FindValueFromPercent(landTiles, landLength, mc.TundraPercent,     False)
		desertTemp      = FindValueFromPercent(landTiles, landLength, mc.DesertMinPercent,     False)
		warmTiles  = []
		warmLength = 0
		waterLength = 0
		coastLength = 0
		oceanTiles  = []
		oceanLength = 0
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if self.pData[i] == mc.WATER:
					waterLength += 1
					found = False
					for direction in range(1, 9):
						xx, yy = GetNeighbor(x, y, direction)
						ii = GetIndex(xx, yy)
						if ii >= 0 and self.pData[ii] != mc.WATER:
							found = True
							break
					if found:
						self.tData[i] = mc.COAST
						coastLength += 1
					else:
						self.tData[i] = mc.OCEAN
						oceanTiles.append(em.data[i])
						oceanLength += 1
				elif cm.TemperatureMap.data[i] < iceTemp:
					self.tData[i] = mc.ICE
				elif cm.TemperatureMap.data[i] < self.tundraTemp:
					self.tData[i] = mc.TUNDRA
				elif self.pData[i] != mc.PEAK:
					warmTiles.append(cm.RainfallMap.data[i])
					warmLength += 1
		extraCoastPercent = max(0.0, mc.coastPercent - float(coastLength)/waterLength)
		if extraCoastPercent > 0.0:
			coastHeight     = FindValueFromPercent(oceanTiles, oceanLength, extraCoastPercent, True)
			for y in range(mc.height):
				for x in range(mc.width):
					i = GetIndex(x, y)
					if self.tData[i] == mc.OCEAN and em.data[i]>coastHeight:
						self.tData[i] = mc.COAST
		print "Warm"
		self.desertRainfall = FindValueFromPercent(warmTiles, warmLength, mc.DesertPercent, False)
		self.plainsRainfall = FindValueFromPercent(warmTiles, warmLength, mc.PlainsPercent, False)
		self.forestRainfall = FindValueFromPercent(warmTiles, warmLength, mc.ForestFactor, False)
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if self.pData[i] != mc.WATER and cm.TemperatureMap.data[i] >= self.tundraTemp:
					if cm.RainfallMap.data[i] < self.desertRainfall:
						if tm.pData[i] == mc.PEAK:
							self.tData[i] = mc.PLAINS
						else:
							if cm.TemperatureMap.data[i] < desertTemp:
								self.tData[i] = mc.PLAINS
							else:
								self.tData[i] = mc.DESERT
					elif cm.RainfallMap.data[i] < self.plainsRainfall:
						self.tData[i] = mc.PLAINS
					else:
						self.tData[i] = mc.GRASS
		print "Jungle Temperature"
		jungleTiles  = []
		jungleLength = 0
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if cm.RainfallMap.data[i] >= self.forestRainfall and self.tData[i] == mc.GRASS and self.pData[i] != mc.PEAK:
					jungleTiles.append(cm.TemperatureMap.data[i])
					jungleLength += 1
		self.jungleTemp = FindValueFromPercent(jungleTiles, jungleLength, mc.JunglePercent, True)
		print "Marsh"
		hotMarshTiles   = []
		hotMarshLength  = 0
		midMarshTiles   = []
		midMarshLength  = 0
		coldMarshTiles  = []
		coldMarshLength = 0
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if self.pData[i] == mc.LAND:
					if self.tData[i] == mc.GRASS:
						if cm.TemperatureMap.data[i] >= self.jungleTemp:
							hotMarshTiles.append(cm.RainfallMap.data[i])
							hotMarshLength += 1
						else:
							midMarshTiles.append(cm.RainfallMap.data[i])
							midMarshLength += 1
					elif self.tData[i] == mc.TUNDRA:
						coldMarshTiles.append(cm.RainfallMap.data[i])
						coldMarshLength += 1
		hotMarshRainfall  = FindValueFromPercent(hotMarshTiles,  hotMarshLength,  mc.HotMarshPercent,  True)
		midMarshRainfall  = FindValueFromPercent(midMarshTiles,  midMarshLength,  mc.MidMarshPercent,  True)
		coldMarshRainfall = FindValueFromPercent(coldMarshTiles, coldMarshLength, mc.ColdMarshPercent, True)
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if self.pData[i] == mc.LAND:
					if self.tData[i] == mc.GRASS:
						if (cm.TemperatureMap.data[i] >= self.jungleTemp and cm.RainfallMap.data[i] >= hotMarshRainfall) or (cm.TemperatureMap.data[i] < self.jungleTemp and cm.RainfallMap.data[i] >= midMarshRainfall):
							self.tData[i] = mc.MARSH
					elif self.tData[i] == mc.TUNDRA:
						if cm.RainfallMap.data[i] >= coldMarshRainfall:
							self.tData[i] = mc.MARSH
	
tm = TerrainMap()

################################################################################

class PangaeaBreaker:
	def __init__(self):
		return


	def breakPangaeas(self):
		if mc.AllowPangeas:
			print "Pangeas are allowed on this map and will not be suppressed."
			return
		gc = CyGlobalContext()
		if gc.getMap().getWorldSize() < 3:
			print "This map is too small for meteors to work properly, so they will not be used."
			return
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		self.areaMap = AreaMap(em.width, em.height, True, True)
		meteorThrown   = False
		pangeaDetected = False
		self.createDistanceMap()
		self.areaMap.defineAreas(isDeepWaterMatch)
		meteorCount = 0
		if not mc.AllowPangeas and gc.getMap().getWorldSize() >= 3:
			while self.isPangea() and meteorCount < mc.maximumMeteorCount:
				pangeaDetected = True
				x, y = self.getMeteorStrike()
				print "A meteor has struck the Earth at %(x)d, %(y)d!!" % {"x":x,"y":y}
				self.castMeteorUponTheEarth(x, y)
				meteorThrown = True
				meteorCount += 1
				self.createDistanceMap()
				self.areaMap.defineAreas(isDeepWaterMatch)
		if not pangeaDetected:
			print "No pangea detected on this map."
		if meteorThrown:
			print "The age of dinosaurs has come to a cataclysmic end."
		if meteorCount == 15:
			print "Maximum meteor count of %d has been reached. Pangaea may still exist." % meteorCount


	def isPangea(self):
		continentList = list()
		for a in self.areaMap.areaList:
			if not a.water:
				continentList.append(a)
		totalLand = 0
		for c in continentList:
			totalLand += c.size
		#sort all the continents by size, largest first
		continentList.sort(lambda x, y:cmp(x.size, y.size))
		continentList.reverse()
		biggestSize = continentList[0].size
		if 0.70 < float(biggestSize) / float(totalLand):
			return True
		return False


	def getMeteorStrike(self):
		continentList = list()
		for a in self.areaMap.areaList:
			if not a.water:
				continentList.append(a)
		#sort all the continents by size, largest first
		continentList.sort(lambda x, y:cmp(x.size, y.size))
		continentList.reverse()
		biggestContinentID = continentList[0].ID
		x, y = self.getHighestCentrality(biggestContinentID)
		return x, y


	def isChokePoint(self, x, y, biggestContinentID):
		circlePoints = self.getCirclePoints(x, y, mc.minimumMeteorSize)
		waterOpposite = False
		landOpposite  = False
		for cp in circlePoints:
			if isDeepWaterMatch(cp.x, cp.y):
				#Find opposite
				ox = x + (x - cp.x)
				oy = y + (y - cp.y)
				if isDeepWaterMatch(ox, oy):
					waterOpposite = True
			else:
				#Find opposite
				ox = x + (x - cp.x)
				oy = y + (y - cp.y)
				if not isDeepWaterMatch(ox, oy):
					landOpposite = True
		if landOpposite and waterOpposite:
			percent = self.getLandPercentInCircle(circlePoints, biggestContinentID)
			if percent >= mc.minimumLandInChoke:
				return True
		return False


	def getLandPercentInCircle(self, circlePoints, biggestContinentID):
		land  = 0
		water = 0
		circlePoints.sort(lambda n, m:cmp(n.y, m.y))
		for n in range(0, len(circlePoints), 2):
			cy = circlePoints[n].y
			if circlePoints[n].x < circlePoints[n + 1].x:
				x1 = circlePoints[n].x
				x2 = circlePoints[n + 1].x
			else:
				x2 = circlePoints[n].x
				x1 = circlePoints[n + 1].x
			landLine,waterLine = self.countCraterLine(x1, x2, cy, biggestContinentID)
			land += landLine
			water += waterLine
		percent = float(land) / float(land + water)
		return percent


	def countCraterLine(self, x1, x2, y, biggestContinentID):
		land  = 0
		water = 0
		for x in range(x1, x2 + 1):
			i = GetHmIndex(x, y)
			if self.areaMap.data[i] == biggestContinentID:
				land += 1
			else:
				water += 1
		return land, water


	def getContinentCenter(self, ID):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		IDCount = 0
		xTotal  = 0
		yTotal  = 0
		for y in range(em.height):
			for x in range(em.width):
				i = GetHmIndex(x, y)
				if self.areaMap.data[i] == ID:
					IDCount += 1
					xTotal  += x
					yTotal  += y
		xCenter = round(float(xTotal) / float(IDCount))
		yCenter = round(float(yTotal) / float(IDCount))
		center = xCenter, yCenter
		return center


	def getDistance(self,x, y, dx, dy):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		xx = x - dx
		if abs(xx) > em.width / 2:
			xx = em.width - abs(xx)
		distance = max(abs(xx), abs(y - dy))
		return distance


	def castMeteorUponTheEarth(self, x, y):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		radius = PRand.randint(mc.minimumMeteorSize, max(mc.minimumMeteorSize + 1, em.width / 16))
		circlePointList = self.getCirclePoints(x, y, radius)
		circlePointList.sort(lambda n, m:cmp(n.y, m.y))
		for n in range(0, len(circlePointList), 2):
			cy = circlePointList[n].y
			if circlePointList[n].x < circlePointList[n + 1].x:
				x1 = circlePointList[n].x
				x2 = circlePointList[n + 1].x
			else:
				x2 = circlePointList[n].x
				x1 = circlePointList[n + 1].x
			self.drawCraterLine(x1, x2, cy)


	def drawCraterLine(self, x1, x2, y):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		if y < 0 or y >= em.height:
			return
		for x in range(x1, x2 + 1):
			i = GetHmIndex(x, y)
			em.data[i] = 0.0


	def getCirclePoints(self, xCenter, yCenter, radius):
		circlePointList = list()
		x = 0
		y = radius
		p = 1 - radius
		self.addCirclePoints(xCenter, yCenter, x, y, circlePointList)
		while (x < y):
			x += 1
			if p < 0:
				p += 2 * x + 1
			else:
				y -= 1
				p += 2 * (x - y) + 1
			self.addCirclePoints(xCenter, yCenter, x, y, circlePointList)
		return circlePointList


	def addCirclePoints(self, xCenter, yCenter, x, y, circlePointList):
		circlePointList.append(CirclePoint(xCenter + x, yCenter + y))
		circlePointList.append(CirclePoint(xCenter - x, yCenter + y))
		circlePointList.append(CirclePoint(xCenter + x, yCenter - y))
		circlePointList.append(CirclePoint(xCenter - x, yCenter - y))
		circlePointList.append(CirclePoint(xCenter + y, yCenter + x))
		circlePointList.append(CirclePoint(xCenter - y, yCenter + x))
		circlePointList.append(CirclePoint(xCenter + y, yCenter - x))
		circlePointList.append(CirclePoint(xCenter - y, yCenter - x))


	def createDistanceMap(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		self.distanceMap = array('i')
		processQueue = []
		for y in range(em.height):
			for x in range(em.width):
				if em.IsBelowSeaLevel(x, y):
					self.distanceMap.append(1000)
				else:
					self.distanceMap.append(0)
					processQueue.append((x, y))
		while len(processQueue) > 0:
			x, y = processQueue[0]
			i = GetHmIndex(x, y)
			del processQueue[0]
			distanceToLand = self.distanceMap[i]
			for direction in range(1, 9):
				xx, yy = GetNeighbor(x, y, direction)
				ii = GetHmIndex(xx, yy)
				if ii >= 0:
					neighborDistanceToLand = self.distanceMap[ii]
					if neighborDistanceToLand > distanceToLand + 1:
						self.distanceMap[ii] = distanceToLand + 1
						processQueue.append((xx, yy))


	def getHighestCentrality(self, ID):
		C = self.createCentralityList(ID)
		C.sort(lambda x, y:cmp(x.centrality, y.centrality))
		C.reverse()
		return C[0].x, C[0].y


	def createContinentList(self, ID):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		C        = []
		indexMap = []
		gap = 6
		n   = 0
		while len(C) == 0:
			gap -= 1
			for y in range(em.height):
				for x in range(em.width):
					i = GetHmIndex(x, y)
					if y % gap == 0 and x % gap == 0 and self.areaMap.data[i] == ID:
						C.append(CentralityScore(x, y))
						indexMap.append(n)
						n += 1
					else:
						indexMap.append(-1)
		n = 0
		for s in C:
			#Check 4 nieghbors
			xx = s.x - gap
			if xx < 0:
				xx = em.width / (gap * gap)
			i = GetHmIndex(xx, s.y)
			if i != -1 and self.areaMap.data[i] == ID:
				s.neighborList.append(indexMap[i])
			xx = s.x + gap
			if xx >= em.width:
				xx = 0
			i = GetHmIndex(xx, s.y)
			if i != -1 and self.areaMap.data[i] == ID:
				s.neighborList.append(indexMap[i])
			yy = s.y - gap
			if yy < 0:
				yy = em.height / (gap * gap)
			i = GetHmIndex(s.x, yy)
			if i != -1 and self.areaMap.data[i] == ID:
				s.neighborList.append(indexMap[i])
			yy = s.y + gap
			if yy > em.height:
				yy = 0
			i = GetHmIndex(s.x, yy)
			if i != -1 and self.areaMap.data[i] == ID:
				s.neighborList.append(indexMap[i])
			n += 1
		return C


	def createCentralityList(self,ID):
		C = self.createContinentList(ID)
		for s in range(len(C)):
			S = []
			P = []
			sigma = []
			d = []
			delta = []
			for t in range(len(C)):
				sigma.append(0)
				d.append(-1)
				P.append([])
				delta.append(0)
			sigma[s] = 1
			d[s] = 0
			Q = []
			Q.append(s)
			while len(Q) > 0:
				v = Q.pop(0)
				S.append(v)
				for w in C[v].neighborList:
					if d[w] < 0:
						Q.append(w)
						d[w] = d[v] + 1
					if d[w] == d[v] + 1:
						sigma[w] = sigma[w] + sigma[v]
						P[w].append(v)
			while len(S) > 0:
				w = S.pop()
				for v in P[w]:
					delta[v] = delta[v] + (sigma[v]/sigma[w]) * (1 + delta[w])
					if w != s:
						C[w].centrality = C[w].centrality + delta[w]
		return C


	def isNeighbor(self, x, y, xx, yy):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		if mc.WrapX:
			mx = xx % em.width
		elif x < 0 or x >= em.width:
			return False
		else:
			mx = xx
		if mc.WrapY:
			my = yy % em.height
		elif y < 0 or y >= em.height:
			return False
		else:
			my = yy
		if abs(x - mx) <= 1 and abs(y - my) <= 1:
			if x == mx and y == my:
				return False
			else:
				return True
		return False

class CirclePoint:
	def __init__(self, x, y):
		self.x = x
		self.y = y

class CentralityScore:
	def __init__(self, x, y):
		self.x = x
		self.y = y
		self.centrality = 0
		self.neighborList = []

def isNonCoastWaterMatch(x, y):
	i = GetIndex(x, y)
	if tm.tData[i] == mc.OCEAN:
		return True
	return False

pb = PangaeaBreaker()

################################################################################

class ContinentMap:
	def __init__(self):
		return


	def GenerateContinentMap(self):
		print "------------------------"
		print "Generating Continent Map"
		print "------------------------"
		self.areaMap = AreaMap(mc.width, mc.height, True, True)
		#self.areaMap.defineAreas(isWaterMatch)
		self.areaMap.defineAreas(isDeepWaterMatch)
		self.newWorldID = self.getNewWorldID()


	def getNewWorldID(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		nID = 0
		continentList = list()
		for a in self.areaMap.areaList:
			if not a.water:
				continentList.append(a)
		#If this was the only continent than we have a pangaea. Oh well.
		if len(continentList) == 1:
			return -1
		totalLand = 0
		for c in continentList:
			totalLand += c.size
		#sort all the continents by size, largest first
		continentList.sort(lambda x, y:cmp(x.size, y.size))
		continentList.reverse()
		#now remove a percentage of the landmass to be considered 'Old World'
		#biggest continent is automatically 'Old World'
		oldWorldSize = continentList[0].size
		oldWorldAvgX = continentList[0].avgX
		oldWorldAvgY = continentList[0].avgY
		del continentList[0]
		#get the next largest continent and temporarily remove from list
		#add it back later and is automatically 'New World'
		mainNewWorld = continentList[0]
		del continentList[0]
		#LM - sort list by proximity
		for c in continentList:
			minX = abs(oldWorldAvgX - c.avgX)
			minY = abs(oldWorldAvgY - c.avgY)
			if mc.WrapX:
				minX = min(minX, mc.width  - minX)
			if mc.WrapY:
				minY = min(minY, mc.height - minY)
			c.distance = math.sqrt(pow(minX, 2) + pow(minY, 2))
		continentList.sort(lambda x, y:cmp(x.distance, y.distance))
		for n in range(len(continentList)):
			oldWorldSize += continentList[0].size
			del continentList[0]
			if float(oldWorldSize) / float(totalLand) > 0.55:
				break
		#add back the mainNewWorld continent
		continentList.append(mainNewWorld)
		#what remains in the list will be considered 'New World'
		#get ID for the next continent, we will use this ID for 'New World'
		#designation
		nID = continentList[0].ID
		del continentList[0] #delete to avoid unnecessary overwrite
		#now change all the remaining continents to also have nID as their ID
		for i in range(em.length):
			for c in continentList:
				if c.ID == self.areaMap.data[i]:
					self.areaMap.data[i] = nID
		return nID

km = ContinentMap()
#OK! now that directions N,S,E,W are important, we have to keep in mind that
#the map plots are ordered from 0,0 in the SOUTH west corner! NOT the northwest
#corner! That means that Y increases as you go north.

################################################################################

class RiverMap:
	def __init__(self):
		#To provide global access without allocating alot of resources for
		#nothing, object initializer must be empty
		return


	def GenerateRiverMap(self):
		print "--------------------"
		print "Generating River Map"
		print "--------------------"
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		self.O = 9 #used for ocean or land without a river
		#averageHeightMap, flowMap, averageRainfallMap and drainageMap are offset from the other maps such that
		#each element coincides with a four tile intersection on the game map
		self.averageHeightMap   = array('d')
		self.flowMap            = array('i')
		self.averageRainfallMap = array('d')
		self.drainageMap        = array('d')
		self.riverMap           = array('i')
		#initialize maps with zeros
		for i in range(em.length):
			self.averageHeightMap.append(0.0)
			self.flowMap.append(0)
			self.averageRainfallMap.append(0.0)
			self.drainageMap.append(0.0)
			self.riverMap.append(self.O)
		#Get highest intersection neighbor
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				maxHeight = 0.0
				for yy in range(y, y - 2, -1):
					for xx in range(x, x + 2):
						ii = GetIndex(xx, yy)
						if ii >= 0:
							#use an average hight of <0 to denote an ocean border
							#this will save processing time later
							if (tm.pData[ii] == mc.WATER):
								maxHeight = -100.0
							elif maxHeight >= 0 and maxHeight < em.data[ii]:
								maxHeight = em.data[ii]
				self.averageHeightMap[i] = maxHeight
		#Now try to silt in any lakes
		self.siltifyLakes()
		self.createLakeDepressions()
		#create flowMap by checking for the lowest of each 4 connected
		#neighbor plus self
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				lowestAlt = self.averageHeightMap[i]
				if (lowestAlt < 0.0):
					#if height is <0 then that means this intersection is
					#adjacent to an ocean and has no flow
					self.flowMap[i] = self.O
				else:
					#First assume this place is lowest, like a 'pit'. Then
					#for each place that is lower, add it to a list to be
					#randomly chosen as the drainage path
					drainList    = list()
					nonDrainList = list()
					self.flowMap[i] = mc.L
					ii = GetIndex(x, y + 1)
					if ii >= 0 and self.averageHeightMap[ii] < lowestAlt:
						drainList.append(mc.N)
					else:
						nonDrainList.append(mc.N)
					ii = GetIndex(x, y - 1)
					if ii >= 0 and self.averageHeightMap[ii] < lowestAlt:
						drainList.append(mc.S)
					else:
						nonDrainList.append(mc.S)
					ii = GetIndex(x - 1, y)
					if ii >= 0 and self.averageHeightMap[ii] < lowestAlt:
						drainList.append(mc.W)
					else:
						nonDrainList.append(mc.W)
					ii = GetIndex(x + 1, y)
					if ii >= 0 and self.averageHeightMap[ii] < lowestAlt:
						drainList.append(mc.E)
					else:
						nonDrainList.append(mc.E)
					#never go straight when you have other choices
					count = len(drainList)
					if count == 3:
						oppDir = GetOppositeDirection(nonDrainList[0])
						for n in range(count):
							if drainList[n] == oppDir:
								del drainList[n]
								break
						count = len(drainList)
					if count > 0:
						choice = int(PRand.random() * count)
						self.flowMap[i] = drainList[choice]
		if mc.ClimateSystem == 0:
			cm = cs
		elif mc.ClimateSystem == 1:
			cm = c3
		else:
			cm = c2
		# add "glacier" sources by adding rainfall to peak tiles. If too cold, no glacier melt, if too hot, no glaciers:
		for i in range(em.length):
			if tm.pData[i] == mc.PEAK:
				self.averageRainfallMap[i] = 4*cm.TemperatureMap.data[i]*(1.0-cm.TemperatureMap.data[i])
		#Create average rainfall map so that each intersection is an average
		#of the rainfall from rm.rainMap
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				total = 0.0
				count = 0.0
				for yy in range(y, y - 2, -1):
					for xx in range(x, x + 2):
						ii = GetIndex(xx, yy)
						if ii >= 0:
							total += cm.RainfallMap.data[ii]
							count += 1.0
				self.averageRainfallMap[i] = total / count
		#Now use the flowMap as a guide to distribute average rainfall.
		#Wherever the most rainfall ends up is where the rivers will be.
		print "Distributing rainfall"
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				flow     = self.flowMap[i]
				rainFall = self.averageRainfallMap[i]
				xx = x
				yy = y
				while (flow != mc.L and flow != self.O):
					if (flow == mc.N):
						yy += 1
					elif (flow == mc.S):
						yy -= 1
					elif (flow == mc.W):
						xx -= 1
					elif (flow == mc.E):
						xx += 1
					ii = GetIndex(xx, yy)
					if ii >= 0:
						#dump rainfall here
						self.drainageMap[ii] += rainFall
						#reset flow
						flow = self.flowMap[ii]
					else:
						break
		if mc.ClimateSystem <= 1:
			riverThreshold = mc.RiverThreshold3
		else:
			riverThreshold = mc.RiverThreshold2
		# TODO: minimum distance between rivers? lower threshold for low-river/low-rain areas?
		for i in range(em.length):
			if self.drainageMap[i] >= riverThreshold:
				self.riverMap[i] = self.flowMap[i]
			else:
				self.riverMap[i] = self.O
		print "River map generated"
		#at this point river should be in tolerance or close to it
		#riverMap is ready for use


	def siltifyLakes(self):
		lakeList = []
		onQueueMap = array('i')
		for y in range(mc.height):
			for x in range(mc.width):
				onQueueMap.append(0)
				i = GetIndex(x, y)
				if self.isLake(x, y):
					lakeList.append((x, y, 1))
					onQueueMap[i] = 1
		largestLength = len(lakeList)
		while len(lakeList) > 0:
			if len(lakeList) > largestLength:
				largestLength = len(lakeList)
			x, y, lakeSize = lakeList[0]
			del lakeList[0]
			i = GetIndex(x, y)
			onQueueMap[i] = 0
			if mc.RiverGenerator == 0:
				if lakeSize > mc.maxSiltPanSizeSDK:
					continue
			else:
				if lakeSize > mc.maxSiltPanSizePW2:
					continue
			lakeSize += 1
			lowestNeighborAlt = self.getLowestNeighborAltitude(x, y)
			self.averageHeightMap[i] = lowestNeighborAlt + 0.005
			for direction in range(1, 5):
				xx, yy = GetNeighbor(x, y, direction)
				ii = GetIndex(xx, yy)
				if ii >= 0 and self.isLake(xx, yy) and onQueueMap[ii] == 0:
					lakeList.append((xx, yy, lakeSize))
					onQueueMap[ii] = 1


	def isLake(self, x, y):
		i = GetIndex(x, y)
		alt = self.averageHeightMap[i]
		if alt < 0.0:
			return False
		for direction in range(1, 5):
			xx, yy = GetNeighbor(x, y, direction)
			ii = GetIndex(xx, yy)
			if ii >= 0 and self.averageHeightMap[ii] < alt:
				return False
		return True


	def getLowestNeighborAltitude(self, x, y):
		lowest = 1.0
		for direction in range(1, 5):
			xx, yy = GetNeighbor(x, y, direction)
			ii = GetIndex(xx, yy)
			if ii >= 0 and self.averageHeightMap[ii] < lowest:
				lowest = self.averageHeightMap[ii]
		return lowest


	def createLakeDepressions(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		lakeList = []
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if self.averageHeightMap[i] > mc.minLakeAltitude:
					lakeList.append((x, y))
		lakeList = ShuffleList(lakeList)
		if mc.ClimateSystem <= 1:
			numLakes = int(em.length * mc.numberOfLakesPerPlot3)
		else:
			numLakes = int(em.length * mc.numberOfLakesPerPlot2)
		for n in range(numLakes):
			x, y = lakeList[n]
			i = GetIndex(x, y)
			lowestAlt = self.getLowestNeighborAltitude(x, y)
			if lowestAlt >= 0.0:
				self.averageHeightMap[i] = lowestAlt - 0.001

rm = RiverMap()

################################################################################

class BonusPlacer:
	def __init__(self):
		return


	def AddBonuses(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		gc = CyGlobalContext()
		CyMap().recalculateAreas()
		self.AssignBonusAreas()
		numBonuses = gc.getNumBonusInfos()
		#Create a list of map indices and shuffle them
		# plotIndexList = []
		# for i in range(em.length):
			# plotIndexList.append(i)
		plotIndexList = ShuffleList(range(em.length))
		#AIAndy - Check which placement orders are used, discard -1
		orderSet = {}
		for i in range(numBonuses):
			bonusInfo = gc.getBonusInfo(self.bonusList[i].eBonus)
			porder = bonusInfo.getPlacementOrder()
			if porder >= 0:
				orderSet[porder] = 1
		porderList = sorted(orderSet.keys())
		startAtIndex = 0
		for order in porderList:
			placementList = []
			for i in range(numBonuses):
				bonusInfo = gc.getBonusInfo(self.bonusList[i].eBonus)
				if bonusInfo.getPlacementOrder() == order:
					for n in range(self.bonusList[i].desiredBonusCount):
						placementList.append(self.bonusList[i].eBonus)
			if len(placementList) > 0:
				placementList = ShuffleList(placementList)
				for eBonus in placementList:
					startAtIndex = self.AddBonusType(eBonus, plotIndexList, startAtIndex)
		#now check to see that all resources have been placed at least once, this
		#pass ignoring area rules
		for i in range(numBonuses):
			bonus = self.bonusList[i]
			if bonus.currentBonusCount == 0 and bonus.desiredBonusCount > 0:
				startAtIndex = self.AddEmergencyBonus(bonus, False, plotIndexList, startAtIndex)
		#now check again to see that all resources have been placed at least once,
		#this time ignoring area rules and also class spacing
		for i in range(numBonuses):
			bonus = self.bonusList[i]
			if bonus.currentBonusCount == 0 and bonus.desiredBonusCount > 0:
				startAtIndex = self.AddEmergencyBonus(bonus, True, plotIndexList, startAtIndex)
		#now report resources that simply could not be placed
		for i in range(numBonuses):
			bonus = self.bonusList[i]
			if bonus.currentBonusCount == 0 and bonus.desiredBonusCount > 0:
				bonusInfo = gc.getBonusInfo(bonus.eBonus)
				print "No room at all found for %(bt)s!!!" % {"bt":bonusInfo.getType()}
			elif bonus.currentBonusCount != bonus.desiredBonusCount:
				bonusInfo = gc.getBonusInfo(bonus.eBonus)
				print "Placed %(cb)d, desired %(db)d for %(bt)s" % {"cb":bonus.currentBonusCount, "db":bonus.desiredBonusCount, "bt":bonusInfo.getType()}


	#AIAndy - Changed to start at the end of the last run in the plot list
	def AddBonusType(self, eBonus, plotIndexList, startAtIndex):
		#first get bonus/area link
		bonus = self.bonusList[self.bonusDict[eBonus]]
		if bonus.currentBonusCount >= bonus.desiredBonusCount:
			return False
		gc = CyGlobalContext()
		bonusInfo = gc.getBonusInfo(eBonus)
		bonusPlaced = False
		plotListLength = len(plotIndexList)
		lastI = 0
		#now add bonuses
		for i in range(startAtIndex, startAtIndex + plotListLength):
			index = 0
			lastI = i
			if i >= plotListLength:
				index = plotIndexList[i - plotListLength]
			else:
				index = plotIndexList[i]
			plot = CyMap().plotByIndex(index)
			x = plot.getX()
			y = plot.getY()
			if self.CanPlaceBonusAt(plot, eBonus, False, False):
				#place bonus
				plot.setBonusType(eBonus)
				bonusPlaced = True
				bonus.currentBonusCount += 1
				groupRange = max(0,bonusInfo.getGroupRange() + int(round(gc.getMap().getWorldSize()/2+0.01)-2))
				#NEW CODE - Fuyu/LM
				#added/maxAdd: avoid grouping ALL the resources of a type together.
				#it's annoying to find 6 wines together and nowhere else on the map.
				added = 0
				if (mc.BonusMaxGroupSize == -1):
					maxAdd = (gc.getMap().getWorldSize() / 2) + 3
				elif (mc.BonusMaxGroupSize == 0):
					maxAdd = PRand.randint(1, gc.getGame().countCivPlayersEverAlive())
				else:
					maxAdd = PRand.randint(1, mc.BonusMaxGroupSize)
				for dx in range(-groupRange, groupRange + 1):
					for dy in range(-groupRange, groupRange + 1):
						#NEW CODE - Fuyu
						if(added >= maxAdd):
							break
						if bonus.currentBonusCount < bonus.desiredBonusCount:
							loopPlot = self.plotXY(x, y, dx, dy)
							if loopPlot != None:
								if loopPlot.getX() == -1:
									raise ValueError, "plotXY returns invalid plots plot= %(x)d, %(y)d" % {"x":x, "y":y}
								if self.CanPlaceBonusAt(loopPlot,eBonus,False,False):
									if PRand.randint(0, 99) < bonusInfo.getGroupRand():
										#place bonus
										loopPlot.setBonusType(eBonus)
										bonus.currentBonusCount += 1
										#NEW CODE - Fuyu
										added += 1
			if bonusPlaced:
				break
		lastI = (lastI + 1) % plotListLength
		return lastI


	#AIAndy - Changed to start at the end of the last run in the plot list and not shuffle an extra plot list
	def AddEmergencyBonus(self, bonus, ignoreClass, plotIndexList, startAtIndex):
		gc = CyGlobalContext()
		bonusInfo = gc.getBonusInfo(bonus.eBonus)
		plotListLength = len(plotIndexList)
		lastI = 0
		fFloodPlains  = gc.getInfoTypeForString("FEATURE_FLOOD_PLAINS")
		fOasis        = gc.getInfoTypeForString("FEATURE_OASIS")
		fKelp         = gc.getInfoTypeForString("FEATURE_KELP")
		#fShallowCoral = gc.getInfoTypeForString("FEATURE_SHALLOW_CORAL")
		#fDeepCoral    = gc.getInfoTypeForString("FEATURE_DEEP_CORAL")
		#fReef         = gc.getInfoTypeForString("FEATURE_REEF")
		for i in range(startAtIndex, startAtIndex + plotListLength):
			index = 0
			lastI = i
			if i >= plotListLength:
				index = plotIndexList[i - plotListLength]
			else:
				index = plotIndexList[i]
			plot = CyMap().plotByIndex(index)
			x = plot.getX()
			y = plot.getY()
			featureEnum = plot.getFeatureType()
			requiredFeature = (featureEnum == fFloodPlains) or (featureEnum == fOasis) or (featureEnum == fKelp)
			if ((ignoreClass and self.PlotCanHaveBonus(plot, bonus.eBonus, False, True)) or self.CanPlaceBonusAt(plot, bonus.eBonus, False, True)) and not requiredFeature:
				#temporarily remove any feature
				if featureEnum != FeatureTypes.NO_FEATURE:
					featureVariety = plot.getFeatureVariety()
					plot.setFeatureType(FeatureTypes.NO_FEATURE, -1)
				#place bonus
				plot.setBonusType(bonus.eBonus)
				bonus.currentBonusCount += 1
				#restore the feature if possible
				if featureEnum != FeatureTypes.NO_FEATURE:
					if bonusInfo == None or bonusInfo.isFeature(featureEnum):
						plot.setFeatureType(featureEnum, featureVariety)
				print "Emergency placement of 1 %(bt)s" % {"bt":bonusInfo.getType()}
				break
		lastI = (lastI + 1) % plotListLength
		return lastI


	def plotXY(self, x, y, dx, dy):
		#The one that civ uses will return junk so I have to make one that will not
		x = (x + dx) % mc.width
		y = y + dy
		if y < 0 or y > mc.height - 1:
			return None
		return CyMap().plot(x, y)


	def AssignBonusAreas(self):
		gc = CyGlobalContext()
		self.areas = CvMapGeneratorUtil.getAreas()
		self.bonusList = list()
		#Create and shuffle the bonus list and keep tally on one-area
		#bonuses and find the smallest min area requirement among those
		numUniqueBonuses = 0
		minLandAreaSize = -1
		numBonuses = gc.getNumBonusInfos()
		for i in range(numBonuses):
			bonus = BonusArea()
			bonus.eBonus = i
			self.bonusList.append(bonus)
			bonusInfo = gc.getBonusInfo(i)
			if bonusInfo.isOneArea():
				numUniqueBonuses += 1
				minAreaSize = bonusInfo.getMinAreaSize()
				if (minLandAreaSize == -1 or minLandAreaSize > minAreaSize) and minAreaSize > 0:
					minLandAreaSize = minAreaSize
		self.bonusList = ShuffleList(self.bonusList)
		self.bonusDict = [0] * numBonuses
		for i in range(numBonuses):
			eBonus = self.bonusList[i].eBonus
			self.bonusDict[eBonus] = i
			self.bonusList[i].desiredBonusCount = self.CalculateNumBonusesToAdd(eBonus)
			bonusInfo = gc.getBonusInfo(eBonus)
			if not bonusInfo.isOneArea():
				continue #Only assign areas to area bonuses
			areaSuitabilityList = list()
			for area in self.areas:
				if area.getNumTiles() >= minLandAreaSize:
					aS = AreaSuitability(area.getID())
					aS.suitability,aS.numPossible = self.CalculateAreaSuitability(area, eBonus)
					areaSuitabilityList.append(aS)
			#Calculate how many areas to assign (numUniqueBonuses will be > 0 if we get here)
			areasPerBonus = 1
			#Sort areaSuitabilityList best first
			areaSuitabilityList.sort(lambda x, y:cmp(x.numPossible, y.numPossible))
			areaSuitabilityList.reverse()
			#assign the best areas to this bonus
			for n in range(areasPerBonus):
				self.bonusList[i].areaList.append(areaSuitabilityList[n].areaID)
			#assign areas that have a high suitability also
			for n in range(areasPerBonus,len(areaSuitabilityList)):
				if areaSuitabilityList[n].suitability > 0.3:
					self.bonusList[i].areaList.append(areaSuitabilityList[n].areaID)


	def CanPlaceBonusAt(self, plot, eBonus, bIgnoreLatitude, bIgnoreArea):
		gc = CyGlobalContext()
		x = plot.getX()
		y = plot.getY()
		areaID = plot.getArea()
		if not self.PlotCanHaveBonus(plot, eBonus, bIgnoreLatitude, bIgnoreArea):
			return False
		# for i in range(DirectionTypes.NUM_DIRECTION_TYPES):
			# loopPlot = plotDirection(x, y, DirectionTypes(i))
			# if loopPlot.getBonusType(TeamTypes.NO_TEAM) != BonusTypes.NO_BONUS and loopPlot.getBonusType(TeamTypes.NO_TEAM) != eBonus:
			   # return False
		bonusInfo = gc.getBonusInfo(eBonus)
		classInfo = gc.getBonusClassInfo(bonusInfo.getBonusClassType())
		if plot.isWater():
			if (CyMap().getNumBonusesOnLand(eBonus) * 100) / (CyMap().getNumBonuses(eBonus) + 1) < bonusInfo.getMinLandPercent():
				return False
		#Make sure there are no bonuses of the same class (but a different type) nearby:
		if classInfo != None:
			try:
				iRange = classInfo.getUniqueRange()
			except:
				iRange = classInfo.getUniqueRange #<--attribute for vanilla
			iRange = max(0, iRange + int(round(gc.getMap().getWorldSize()/2+0.01)-2))
			iRange = max(0, int(iRange - (round(mc.BonusBonus) - 1)))
			for dx in range(-iRange, iRange + 1):
				for dy in range(-iRange, iRange + 1):
					loopPlot = self.plotXY(x, y, dx, dy)
					if loopPlot != None:
						if areaID == loopPlot.getArea():
							if plotDistance(x, y, loopPlot.getX(), loopPlot.getY()) <= iRange:
								eOtherBonus = loopPlot.getBonusType(TeamTypes.NO_TEAM)
								if eOtherBonus != BonusTypes.NO_BONUS:
									if gc.getBonusInfo(eOtherBonus).getBonusClassType() == bonusInfo.getBonusClassType():
										return False
		#Make sure there are no bonuses of the same type nearby:
		iRange = max(0, bonusInfo.getUniqueRange() + int(round(gc.getMap().getWorldSize()/2+0.01)-2))
		iRange = max(0, int(iRange - (round(mc.BonusBonus) - 1)))
		for dx in range(-iRange, iRange + 1):
			for dy in range(-iRange, iRange + 1):
				loopPlot = self.plotXY(x, y, dx, dy)
				if loopPlot != None:
					if areaID == loopPlot.getArea():
						if plotDistance(x, y, loopPlot.getX(), loopPlot.getY()) <= iRange:
							eOtherBonus = loopPlot.getBonusType(TeamTypes.NO_TEAM)
							if eOtherBonus != BonusTypes.NO_BONUS:
								if eOtherBonus == eBonus:
									return False
		return True


	def PlotCanHaveBonus(self, plot, eBonus, bIgnoreLatitude, bIgnoreArea):
		#This function is like CvPlot::canHaveBonus but will ignore blocking features and checks for a valid area.
		if eBonus == BonusTypes.NO_BONUS:
			return True
		if plot.getBonusType(TeamTypes.NO_TEAM) != BonusTypes.NO_BONUS:
			return False

		#################################################
		## MongooseMod 3.5 BEGIN
		#################################################

		gc = CyGlobalContext()
		bonusInfo = gc.getBonusInfo(eBonus)
		if plot.getFeatureType() != FeatureTypes.NO_FEATURE:
			if not bonusInfo.isFeature(plot.getFeatureType()) or  not bonusInfo.isFeatureTerrain(plot.getTerrainType()):
				return False
		elif plot.isPeak():
			if not bonusInfo.isTerrain(plot.getTerrainType()) and not bonusInfo.isFeatureTerrain(plot.getTerrainType()):
				return False
		else:
			if not bonusInfo.isTerrain(plot.getTerrainType()):
				return False
		if plot.isFlatlands():
			if not bonusInfo.isFlatlands():
				return False
		elif plot.isHills():
			if not bonusInfo.isHills():
				return False
		elif plot.isPeak():
			if not bonusInfo.isPeaks():
				return False

		#################################################
		## MongooseMod 3.5 END
		#################################################

		if bonusInfo.isNoRiverSide():
			if plot.isRiverSide():
				return False
		if bonusInfo.getMinAreaSize() != -1:
			if plot.area().getNumTiles() < bonusInfo.getMinAreaSize():
				return False
		if not bIgnoreLatitude:
			if plot.getLatitude() > bonusInfo.getMaxLatitude():
				return False
			if plot.getLatitude() < bonusInfo.getMinLatitude():
				return False
		if not plot.isPotentialCityWork():
			return False
		if bonusInfo.isOneArea() and not bIgnoreArea:
			areaID = plot.getArea()
			areaFound = False
			i = self.bonusDict[eBonus]
			areaList = self.bonusList[i].areaList
			for n in range(len(areaList)):
				if areaList[n] == areaID:
					areaFound = True
					break
			if not areaFound:
				return False
		return True


	def CalculateNumBonusesToAdd(self, eBonus):
		#This is like the function in CvMapGenerator except it uses
		#self.PlotCanHaveBonus instead of CvPlot::canHaveBonus
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		gc = CyGlobalContext()
		bonusInfo = gc.getBonusInfo(eBonus)
		if bonusInfo.getPlacementOrder() < 0:
			return 0
		rand1 = PRand.randint(0, bonusInfo.getRandAppearance1())
		rand2 = PRand.randint(0, bonusInfo.getRandAppearance2())
		rand3 = PRand.randint(0, bonusInfo.getRandAppearance3())
		rand4 = PRand.randint(0, bonusInfo.getRandAppearance4())
		baseCount = bonusInfo.getConstAppearance() + rand1 + rand2 + rand3 + rand4
		bIgnoreLatitude = False
		bIgnoreArea     = True
		landTiles   = 0
		numPossible = 0
		if bonusInfo.getTilesPer() > 0:
			for i in range(em.length):
				plot = CyMap().plotByIndex(i)
				if self.PlotCanHaveBonus(plot, eBonus, bIgnoreLatitude, bIgnoreArea):
					numPossible += 1
			landTiles += numPossible / bonusInfo.getTilesPer()
		players = CyGame().countCivPlayersAlive() * bonusInfo.getPercentPerPlayer() / 100
		bonusCount = baseCount * (landTiles + players) / 100
		bonusCount = max(1, int(bonusCount * mc.BonusBonus))
		return bonusCount


	def GetUniqueBonusTypeCountInArea(self, area):
		gc = CyGlobalContext()
		areaID = area.getID()
		uniqueBonusCount = 0
		for i in range(len(self.bonusList)):
			areaList = self.bonusList[i].areaList
			bonusInfo = gc.getBonusInfo(self.bonusList[i].eBonus)
			if not bonusInfo.isOneArea():
				continue
			for n in range(len(areaList)):
				if areaList[n] == areaID:
					uniqueBonusCount += 1
					break
		return uniqueBonusCount


	def GetSameClassTypeCountInArea(self, area, eBonus):
		gc = CyGlobalContext()
		areaID = area.getID()
		uniqueBonusCount = 0
		bonusInfo = gc.getBonusInfo(eBonus)
		eClass = bonusInfo.getBonusClassType()
		if eClass == BonusClassTypes.NO_BONUSCLASS:
			return 0
		classInfo = gc.getBonusClassInfo(eClass)
		if classInfo == None:
			return 0
		try:
			uRange = classInfo.getUniqueRange()
		except:
			uRange = classInfo.getUniqueRange #<--vanilla Civ4
		uRange = max(0, int(uRange - (round(mc.BonusBonus) - 1)))
		for i in range(len(self.bonusList)):
			areaList = self.bonusList[i].areaList
			bonusInfo = gc.getBonusInfo(self.bonusList[i].eBonus)
			if not bonusInfo.isOneArea():
				continue
			if bonusInfo.getBonusClassType() != eClass:
				continue
			for n in range(len(areaList)):
				if areaList[n] == areaID:
					uniqueBonusCount += 1
					break
		#Same class types tend to really crowd out any bonus types that are placed later. A single cow can block
		#5 * 5 squares of pig territory for example. Probably shouldn't place them on the same area at all, but
		#sometimes it might be necessary.
		return uniqueBonusCount * uRange * uRange


	def CalculateAreaSuitability(self, area, eBonus):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		gc = CyGlobalContext()
		areaID = area.getID()
		uniqueTypesInArea    = self.GetUniqueBonusTypeCountInArea(area)
		sameClassTypesInArea = self.GetSameClassTypeCountInArea(area, eBonus)
		#Get the raw number of suitable tiles
		numPossible = 0
		for i in range(em.length):
			plot = CyMap().plotByIndex(i)
			if plot.getArea() == areaID:
				if self.PlotCanHaveBonus(plot, eBonus, False, True):
					numPossible += 1
		numPossible = numPossible / (uniqueTypesInArea + sameClassTypesInArea + 1)
		suitability = float(numPossible) / float(area.getNumTiles())
		return suitability, numPossible

class BonusArea:
	def __init__(self):
		self.eBonus = -1
		self.desiredBonusCount = -1
		self.currentBonusCount = 0
		self.areaList = list()

class AreaSuitability:
	def __init__(self, areaID):
		self.areaID = areaID
		self.suitability = 0
		self.numPossible = 0

bp = BonusPlacer()

################################################################################

class StartingPlotFinder:
	def __init__(self):
		return


	def CachePlotValue(self):
		self.inlandValueList  = []
		self.inlandFoodList   = []
		self.coastalValueList = []
		self.coastalFoodList  = []
		for y in range(mc.height):
			for x in range(mc.width):
				food, value = self.getPlotPotentialValueUncached(x, y, False)
				self.inlandValueList.append(value)
				self.inlandFoodList.append(food)
				food, value = self.getPlotPotentialValueUncached(x, y, True)
				self.coastalValueList.append(value)
				self.coastalFoodList.append(food)


	def SetStartingPlots(self):
		# try:
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		gc = CyGlobalContext()
		self.CachePlotValue()
		iPlayers = gc.getGame().countCivPlayersEverAlive()
		#Shuffle players so the same player doesn't always get the first pick.
		#lifted from Highlands.py that ships with Civ.
		player_list = []
		for plrCheckLoop in range(gc.getMAX_CIV_PLAYERS()):
			if CyGlobalContext().getPlayer(plrCheckLoop).isEverAlive():
				player_list.append(plrCheckLoop)
		shuffledPlayers = []
		for playerLoop in range(iPlayers):
			iChoosePlayer = PRand.randint(0, len(player_list) - 1)
			shuffledPlayers.append(player_list[iChoosePlayer])
			del player_list[iChoosePlayer]

		CyMap().recalculateAreas()
		areas = CvMapGeneratorUtil.getAreas()
		#get old/new world status
		areaOldWorld = self.setupOldWorldAreaList()
		print "len(areaOldWorld) = %d" % len(areaOldWorld)
		#LM - Set up a map that merges Coast-linked landmasses so we can allow island starts while still ensuring adequate expansion room.
		regionMap = AreaMap(mc.width, mc.height, True, True)
		regionMap.defineAreas(isDeepWaterMatch)
		#LM - Set up a map that divides areas by Peaks so we can prevent starting locations from being walled-off in small pockets.
		if gc.getGame().getStartEra() < 3:
			self.peakMap = AreaMap(mc.width, mc.height, True, True)
			self.peakMap.defineAreas(isPeakWaterMatch)

		self.startingAreaList = list()
		self.startingAreaList2 = list()
		if mc.SeaLevel == 0:
			if mc.AllowNewWorld:
				iWorldSizeFactor = 3
			else:
				iWorldSizeFactor = 5
		elif mc.SeaLevel == 1:
			if mc.AllowNewWorld:
				iWorldSizeFactor = 3.5
			else:
				iWorldSizeFactor = 6
		elif mc.SeaLevel == 2:
			if mc.AllowNewWorld:
				iWorldSizeFactor = 2.5
			else:
				iWorldSizeFactor = 4
		elif mc.SeaLevel == 3:
			if mc.AllowNewWorld:
				iWorldSizeFactor = 4
			else:
				iWorldSizeFactor = 7
		else:
			if mc.AllowNewWorld:
				iWorldSizeFactor = 2
			else:
				iWorldSizeFactor = 3
		self.iMinIslandSize = 5 + int(round(gc.getMap().getWorldSize() * iWorldSizeFactor))
		iMinRegionSize = min(20, self.iMinIslandSize * 4)
		for i in range(len(areas)):
			if areaOldWorld[i] and areas[i].getNumTiles() >= self.iMinIslandSize:
				iRegionSize = 0
				for pI in range(em.length):
					plot = CyMap().plotByIndex(pI)
					if plot.getArea() == areas[i].getID():
						iRegionSize = regionMap.getAreaByID(regionMap.data[pI]).size
						iRegionSize2 = self.peakMap.getAreaByID(self.peakMap.data[pI]).size
						break
				if iRegionSize >= iMinRegionSize:
					startArea = StartingArea(areas[i].getID())
					self.startingAreaList.append(startArea)
				if iRegionSize2 >= iMinRegionSize:
					startArea2 = areas[i].getID()
					self.startingAreaList2.append(startArea2)
		
		#SCHRAMM ADD
		# stratList = list()
		# stratList.append(gc.getInfoTypeForString("BONUS_HORSE"))
		# stratList.append(gc.getInfoTypeForString("BONUS_IVORY"))
		# stratList.append(gc.getInfoTypeForString("BONUS_CAMEL"))
		# stratList.append(gc.getInfoTypeForString("BONUS_OBSIDIAN"))
		# stratList.append(gc.getInfoTypeForString("BONUS_COPPER"))
		# stratList.append(gc.getInfoTypeForString("BONUS_IRON"))
		# stratList.append(gc.getInfoTypeForString("BONUS_TIMBER"))
		# stratList.append(gc.getInfoTypeForString("BONUS_BAMBOO"))
		# startPlots = list()
		# # first loop through plots (universal values)
		# numCityPlots = gc.getNUM_CITY_PLOTS()
		# facDR = 0.5 # reduce value for direct
		# facFC = 0.15 # reduce value for fat cross
		# plotList = [(0,0,0,  0.0,        [0],False,  False,  False,  False)]*em.length
		# #            i,x,y,value,cityBonuses,bPeak,bDesert,bTundra,bJungle
		# for x in range(em.width):
			# for y in range(em.height):
				# i = GetHmIndex(x, y)
				# plot = CyMap().plot(x, y)
				# if not (plot.isWater() or plot.isPeak()) and plot.getArea() in self.startingAreaList2:
					# # distance to other start locations
					# value = 0.0
					# bPeak = False
					# bDesert = False
					# bTundra = False
					# bJungle = False
					# # start plot value
					# if plot.isRiver():
						# value += 8.0 # rivers are almost essential
					# elif plot.isFreshWater():
						# value += 3.0 # though freshwater is okay
					# if plot.isCoastalLand:
						# value += 5.0 # coast is good
					# if plot.isHills():
						# value += 3.0 # hills for defence
					# cityBonuses = list()
					# cityBonuses.append(plot.getBonusType(TeamTypes.NO_TEAM))
					# # terrains
					# if plot.getTerrainType() == gc.getInfoTypeForString("TERRAIN_DESERT"):
						# bDesert = True
					# elif plot.getTerrainType() == gc.getInfoTypeForString("TERRAIN_TUNDRA"):
						# bTundra = True
					# if plot.getFeatureType() == gc.getInfoTypeForString('FEATURE_JUNGLE'):
						# bJungle = True
					# # DIRECT neighbours:
					# for dir in range(1,9):
						# xx, yy = GetNeighbor(x, y, dir)
						# ii = GetHmIndex(xx, yy)
						# if ii >= 0:
							# plotII = CyMap().plotByIndex(ii)
							# if not plotII.isPeak():	
								# food       = plotII.calculateBestNatureYield(YieldTypes.YIELD_FOOD,       TeamTypes.NO_TEAM)
								# production = plotII.calculateBestNatureYield(YieldTypes.YIELD_PRODUCTION, TeamTypes.NO_TEAM)
								# commerce   = plotII.calculateBestNatureYield(YieldTypes.YIELD_COMMERCE,   TeamTypes.NO_TEAM)
								# value += facDR*(food + production + commerce) # equal balance right now
							# else:
								# bPeak = True
								# continue
							# if plotII.isRiverSide():
								# value += facDR*1.0 # river commerce
							# if plotII.isFreshWater() and not plotII.isHills():
								# value += facDR*1.0 # freshwater farms
							# cityBonuses.append(plotII.getBonusType(TeamTypes.NO_TEAM))
							# # terrains
							# if not bDesert and plotII.getTerrainType() == gc.getInfoTypeForString("TERRAIN_DESERT"):
								# bDesert = True
							# elif plotII.getTerrainType() == gc.getInfoTypeForString("TERRAIN_TUNDRA"):
								# bTundra = True
							# if plotII.getFeatureType() == gc.getInfoTypeForString('FEATURE_JUNGLE'):
								# bJungle = True
					# # FAT CROSS neighbours:
					# for ii in range(9,21):
						# plotII = plotCity(x, y, ii)
						# if not plotII.isPeak():	
							# food       = plotII.calculateBestNatureYield(YieldTypes.YIELD_FOOD,       TeamTypes.NO_TEAM)
							# production = plotII.calculateBestNatureYield(YieldTypes.YIELD_PRODUCTION, TeamTypes.NO_TEAM)
							# commerce   = plotII.calculateBestNatureYield(YieldTypes.YIELD_COMMERCE,   TeamTypes.NO_TEAM)
							# value += facFC*(food + production + commerce) # equal balance right now
						# else:
							# bPeak = True
							# continue
						# if plotII.isRiverSide():
							# value += facFC*1.0 # river commerce
						# if plotII.isFreshWater() and not plotII.isHills():
							# value += facFC*1.0 # freshwater farms
						# cityBonuses.append(plotII.getBonusType(TeamTypes.NO_TEAM))
						# # terrains
						# if not bDesert and plotII.getTerrainType() == gc.getInfoTypeForString("TERRAIN_DESERT"):
							# bDesert = True
						# elif plotII.getTerrainType() == gc.getInfoTypeForString("TERRAIN_TUNDRA"):
							# bTundra = True
						# if plotII.getFeatureType() == gc.getInfoTypeForString('FEATURE_JUNGLE'):
							# bJungle = True
					# if bPeak:
						# value += 1.0 # peak for myth of sky
					# plotList[i] = (i,x,y,value,cityBonuses,bPeak,bDesert,bTundra,bJungle)
		# first = True
		# for playerID in shuffledPlayers:
			# player = gc.getPlayer(playerID)
			# bonusList = list()
			# #print("TECH_FISHING: ",gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_FISHING')))
			# if gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_FISHING')):
				# bonusList.append(gc.getInfoTypeForString("BONUS_CLAM"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_CRAB"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_FISH"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_SHRIMP"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_PEARLS"))
			# #print("TECH_HUNTING: ",gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_HUNTING')))
			# if gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_HUNTING')):
				# bonusList.append(gc.getInfoTypeForString("BONUS_COW"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_DEER"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_PIG"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_FUR"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_BISON"))
			# #print("TECH_AGRICULTURE: ",gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_AGRICULTURE')))
			# if gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_AGRICULTURE')):
				# bonusList.append(gc.getInfoTypeForString("BONUS_CORN"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_POTATO"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_RICE"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_WHEAT"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_WINE"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_PAPYRUS"))
			# #print("TECH_WEAVING: ",gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_WEAVING')))
			# if gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_WEAVING')):
				# bonusList.append(gc.getInfoTypeForString("BONUS_SHEEP"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_SILK"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_COTTON"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_DYE"))
			# #print("TECH_STONE_TOOLS: ",gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_STONE_TOOLS')))
			# if gc.getTeam(player.getTeam()).isHasTech(CvUtil.findInfoTypeNum(gc.getTechInfo, gc.getNumTechInfos(), 'TECH_STONE_TOOLS')):
				# bonusList.append(gc.getInfoTypeForString("BONUS_STONE"))
				# bonusList.append(gc.getInfoTypeForString("BONUS_OBSIDIAN"))
			# #print(bonusList)
			# plotValues = list()
			# for x in range(em.width):
				# for y in range(em.height):
					# i = GetHmIndex(x, y)
					# plot = CyMap().plot(x, y)
					# if not (plot.isWater() or plot.isPeak()) and plot.getArea() in self.startingAreaList2:
						# # distance to other start locations
						# minDist = 99.0
						# for starts in startPlots:
							# xDist = abs(x-starts[0])
							# yDist = abs(y-starts[1])
							# if mc.WrapX:
								# xDist = min(xDist, mc.width  - xDist)
							# if mc.WrapY:
								# yDist = min(yDist, mc.height - yDist)
							# minDist = min( minDist , math.sqrt(pow(xDist, 2) + pow(yDist, 2)) )
						# if minDist == 99.0 and not first:
							# print "error in minDist between starts"
							# print(minDist,x,y,xDist,yDist,starts)
						# if minDist > 10.0:
							# i,x,y,value,cityBonuses,bPeak,bDesert,bTundra,bJungle = plotList[i]
							# # add bonus values
							# for bonus in bonusList:
								# value += 5.0*cityBonuses.count(bonus)
							# for bonus in stratList:
								# value += 3.0*cityBonuses.count(bonus)
							# # Civilization specific location biases
							# lat = em.GetLatitudeForY(y)
							# latFrac = (lat - mc.bottomLatitude) / (mc.topLatitude - mc.bottomLatitude)
							# latabsFrac = abs(lat) / mc.topLatitude
							# #locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
							# #locFrac = math.sin(math.pi*latFrac)**2
							# locFrac = 1.0
							# if (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_AMERICA")):
								# desLat = 40.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_ARABIA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 30.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_ASSYRIA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_AZTEC")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bJungle: # bias for jungle
									# value += 20.0
								# if (gc.getInfoTypeForString("BONUS_CANNABIS") in cityBonuses) or (gc.getInfoTypeForString("BONUS_TOBACCO") in cityBonuses) or (gc.getInfoTypeForString("BONUS_INCENSE") in cityBonuses): # bias for religion bonuses
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_BABYLON")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_BYZANTIUM")):
								# desLat = 41.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_CARTHAGE")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 10.0
								# if plot.isCoastalLand: # bias for coast
									# value += 20.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_CELT")):
								# desLat = 48.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_CHINA")):
								# desLat = 35.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_EGYPT")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 30.0
								# if bJungle: # bias against jungle
									# value -= 20.0
								# if (gc.getInfoTypeForString("BONUS_STONE") in cityBonuses) or (gc.getInfoTypeForString("BONUS_MARBLE") in cityBonuses): # bias for religion bonuses
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_ENGLAND")):
								# desLat = 51.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if gc.getInfoTypeForString("BONUS_SHEEP") in cityBonuses: # bias for historical bonus
									# value += 15.0
								# if plot.isCoastalLand: # bias for coast
									# value += 40.0
								# if bJungle: # bias against jungle
									# value -= 20.0
								# if plot.area().getNumTiles() <= 30: # bias for island
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_ETHIOPIA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 10.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_FRANCE")):
								# desLat = 49.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bJungle: # bias against jungle
									# value -= 20.0
								# if (gc.getInfoTypeForString("BONUS_COW") in cityBonuses) or (gc.getInfoTypeForString("BONUS_DEER") in cityBonuses): # bias for historical bonus
									# value += 15.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_GERMANY")):
								# desLat = 52.5 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_GREECE")):
								# desLat = 38.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if plot.isCoastalLand: # bias for coast
									# value += 20.0
								# if bPeak: # bias for peak
									# value += 20.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_HITTITES")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_HOLY_ROMAN")):
								# desLat = 49.5 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_INCA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bPeak: # bias for peak
									# value += 30.0
								# if (gc.getInfoTypeForString("BONUS_CANNABIS") in cityBonuses) or (gc.getInfoTypeForString("BONUS_TOBACCO") in cityBonuses) or (gc.getInfoTypeForString("BONUS_INCENSE") in cityBonuses): # bias for religion bonuses
									# value += 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_INDIA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias against desert
									# value -= 10.0
								# if bJungle: # bias for jungle
									# value += 20.0
								# if (gc.getInfoTypeForString("BONUS_COW") in cityBonuses) or (gc.getInfoTypeForString("BONUS_IVORY") in cityBonuses): # bias for religion bonuses
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_IROQUOIS")):
								# desLat = 43.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
								# if (gc.getInfoTypeForString("BONUS_CANNABIS") in cityBonuses) or (gc.getInfoTypeForString("BONUS_TOBACCO") in cityBonuses) or (gc.getInfoTypeForString("BONUS_INCENSE") in cityBonuses): # bias for religion bonuses
									# value += 15.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_JAPAN")):
								# desLat = 36.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if plot.isCoastalLand: # bias for coast
									# value += 40.0
								# if bPeak: # bias for peak
									# value += 20.0
								# if plot.area().getNumTiles() <= 30: # bias for island
									# value += 30.0
								# if (gc.getInfoTypeForString("BONUS_TIMBER") in cityBonuses) or (gc.getInfoTypeForString("BONUS_BAMBOO") in cityBonuses): # bias for religion bonuses
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_KHMER")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bJungle: # bias for jungle
									# value += 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_KOREA")):
								# desLat = 38.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_MALI")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_MAYA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias against desert
									# value -= 20.0
								# if bJungle: # bias for jungle
									# value += 20.0
								# if (gc.getInfoTypeForString("BONUS_CANNABIS") in cityBonuses) or (gc.getInfoTypeForString("BONUS_TOBACCO") in cityBonuses) or (gc.getInfoTypeForString("BONUS_INCENSE") in cityBonuses): # bias for religion bonuses
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_MONGOL")):
								# desLat = 47.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bJungle: # bias against jungle
									# value -= 20.0
								# if (gc.getInfoTypeForString("BONUS_HORSE") in cityBonuses): # bias for historical bonus
									# value += 30.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_NATIVE_AMERICA")):
								# desLat = 46.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bJungle: # bias against jungle
									# value -= 20.0
								# if (gc.getInfoTypeForString("BONUS_CANNABIS") in cityBonuses) or (gc.getInfoTypeForString("BONUS_TOBACCO") in cityBonuses) or (gc.getInfoTypeForString("BONUS_INCENSE") in cityBonuses): # bias for religion bonuses
									# value += 15.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_NETHERLANDS")):
								# desLat = 52.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if plot.isCoastalLand: # bias for coast
									# value += 40.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_OTTOMAN")):
								# desLat = 41.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_PERSIA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_PORTUGAL")):
								# desLat = 39.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 10.0
								# if plot.isCoastalLand: # bias for coast
									# value += 40.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_ROME")):
								# desLat = 42.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 10.0
								# if plot.isCoastalLand: # bias for coast
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_RUSSIA")):
								# desLat = 56.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bTundra: # bias for tundra
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_SIAM")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bJungle: # bias for jungle
									# value += 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_SPAIN")):
								# desLat = 40.5 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 10.0
								# if plot.isCoastalLand: # bias for coast
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_SUMERIA")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
								# if bDesert: # bias for desert
									# value += 10.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_VIKING")):
								# desLat = 56.0 # abs latitude weighting
								# locFrac = math.sin(math.pi*latabsFrac**(-0.69314718/math.log(abs(desLat)/mc.topLatitude)))**2
								# if bDesert: # bias against desert
									# value -= 30.0
								# if bTundra: # bias for tundra
									# value += 30.0
								# if plot.isCoastalLand: # bias for coast
									# value += 50.0
								# if bJungle: # bias against jungle
									# value -= 20.0
							# elif (player.getCivilizationType() == gc.getInfoTypeForString("CIVILIZATION_ZULU")):
								# locFrac = math.sin(math.pi*latFrac)**2 # equator weighting
							# value *= locFrac
							# #print(playerID,x,y,value,minDist,bonusEnum,bonusEnum in bonusList)
							# plotValues.append((x,y,value,minDist))
			# if not plotValues:
				# sortedPlots = sorted(plotList, key = lambda x: x[3], reverse=True)
				# plotValues = [(sortedPlots[0][1],sortedPlots[0][2],sortedPlots[0][3],99.0)]
			# else:
				# plotValues = sorted(plotValues, key = lambda x: x[2], reverse=True)
			# sPlot =CyMap().plot(plotValues[0][0], plotValues[0][1])
			# player.setStartingPlot(sPlot, True)
			# startPlots.append( (plotValues[0][0], plotValues[0][1]) )
			# print(playerID,plotValues[0][0], plotValues[0][1], plotValues[0][2], plotValues[0][3])
			# if first:
				# first = False
		# SCHRAMM ADD END
		
		# SCHRAMM REMOVE START
		# Get the value of the whole old world
		oldWorldValue = 0
		for i in range(len(self.startingAreaList)):
			oldWorldValue += self.startingAreaList[i].rawValue
		#calulate value per player of old world
		oldWorldValuePerPlayer = oldWorldValue / len(shuffledPlayers)
		#Sort startingAreaList by rawValue
		self.startingAreaList.sort(lambda x, y: cmp(x.rawValue, y.rawValue))
		#Get rid of areas that have less value than oldWorldValuePerPlayer
		#as they are too small to put a player on, however leave at least
		#half as many continents as there are players, just in case the
		#continents are *all* quite small.
		#LM - max(1) is not necessary! Use max(0) in case it's already at or below the minimum number of areas allowed.
		numAreas = max(0, len(self.startingAreaList) - len(shuffledPlayers) / 2)
		for i in range(numAreas):
			if self.startingAreaList[0].rawValue < oldWorldValuePerPlayer:
				del self.startingAreaList[0]
			else:
				break #All remaining should be big enough
		#Recalculate the value of the whole old world
		oldWorldValue = 0
		for i in range(len(self.startingAreaList)):
			oldWorldValue += self.startingAreaList[i].rawValue
		#Recalulate value per player of old world so we are starting more accurately
		oldWorldValuePerPlayer = oldWorldValue / len(shuffledPlayers)
		#Record the ideal number of players for each continent
		for startingArea in self.startingAreaList:
			#LM - Store fractional values for accurate scaling below.
			startingArea.idealNumberOfPlayers = float(startingArea.rawValue) / float(oldWorldValuePerPlayer)
		#Now we want best first
		self.startingAreaList.reverse()
		print "number of starting areas is %(s)3d" % {"s":len(self.startingAreaList)}
		#LM - This iteration-based while loop is a complete mess. Not only is it slow and inefficient, but it
		#ONLY MODIFIES THE BEST/LARGEST LANDMASS'S PLAYER COUNT, no matter HOW far off it is in either direction!
		#You can EASILY end up with a super-crowded main landmass, or a nearly-deserted one, this way.
		#Player count assignments SHOULD SCALE PROPORTIONATELY!!!
		floatTotal = 0.0
		for startingArea in self.startingAreaList:
			floatTotal += startingArea.idealNumberOfPlayers
		fRatio = float(len(shuffledPlayers)) / floatTotal
		for startingArea in self.startingAreaList:
			startingArea.idealNumberOfPlayers *= fRatio
		#LM - Reallocate players as needed to fix any overloaded landmasses.
		iterations = len(self.startingAreaList)
		bSpaceAvailable = True
		while iterations > 0 and bSpaceAvailable:
			for startingArea in self.startingAreaList:
				difference = startingArea.idealNumberOfPlayers - float(len(startingArea.plotList))
				if difference > 0.0:
					searchTotal = 0.0
					for searchArea in self.startingAreaList:
						if searchArea.idealNumberOfPlayers < float(len(searchArea.plotList)):
							searchTotal += searchArea.idealNumberOfPlayers
					if searchTotal > 0.0:
						startingArea.idealNumberOfPlayers = float(len(startingArea.plotList))
						fRatio = (searchTotal + difference) / searchTotal
						for searchArea in self.startingAreaList:
							if searchArea.idealNumberOfPlayers < float(len(searchArea.plotList)):
								searchArea.idealNumberOfPlayers *= fRatio
					else:
						raise ValueError, "Not enough room on the map to place all players!"
						bSpaceAvailable = False
						break
			iterations -= 1
		#LM - Done with fractional values, finally.
		for startingArea in self.startingAreaList:
			startingArea.idealNumberOfPlayers = int(round(startingArea.idealNumberOfPlayers))
		#LM - Total player allocation should be pretty close to the correct number here. Smooth out any difference that's left.
		idealTotal = 0
		for startingArea in self.startingAreaList:
			idealTotal += startingArea.idealNumberOfPlayers
		if idealTotal < len(shuffledPlayers):
			iNum = len(shuffledPlayers) - idealTotal
			while iNum > 0:
				iEntry = iNum
				for startingArea in self.startingAreaList:
					if startingArea.idealNumberOfPlayers < len(startingArea.plotList):
						startingArea.idealNumberOfPlayers += 1
						iNum -= 1
						if iNum == 0:
							break
				if iNum == iEntry:
					raise ValueError, "Not enough room on the map to place all players!"
					break
		elif idealTotal > len(shuffledPlayers):
			iNum = idealTotal - len(shuffledPlayers)
			while iNum > 0:
				iEntry = iNum
				for startingArea in self.startingAreaList:
					if startingArea.idealNumberOfPlayers > 0:
						startingArea.idealNumberOfPlayers -= 1
						iNum -= 1
						if iNum == 0:
							break
				if iNum == iEntry:
					raise ValueError, "Not enough room on the map to place all players!"
					break
		#Assign players.
		for startingArea in self.startingAreaList:
			for i in range(startingArea.idealNumberOfPlayers):
				startingArea.playerList.append(shuffledPlayers[0])
				del shuffledPlayers[0]
			startingArea.FindStartingPlots()
		if len(shuffledPlayers) > 0:
			raise ValueError, "Some players not placed in starting plot finder!"
		#Now set up for normalization
		self.plotList = list()
		for startingArea in self.startingAreaList:
			for i in range(len(startingArea.plotList)):
				self.plotList.append(startingArea.plotList[i])
		#Remove bad features. (Jungle in the case of standard game)
		#also ensure minimum hills
		for i in range(len(self.plotList)):
			if not self.plotList[i].vacant:
				self.ensureMinimumHills(self.plotList[i].x, self.plotList[i].y)
		#find the best totalValue
		self.plotList.sort(lambda x, y:cmp(x.totalValue, y.totalValue))
		self.plotList.reverse()
		bestTotalValue = self.plotList[0].totalValue
		for i in range(len(self.plotList)):
			if not self.plotList[i].vacant:
				currentTotalValue = self.plotList[i].totalValue
				percentLacking = 1.0 - (float(currentTotalValue) / float(bestTotalValue))
				if percentLacking > 0:
					bonuses = min(5, int(percentLacking / 0.2))
					self.boostCityPlotValue(self.plotList[i].x, self.plotList[i].y, bonuses, self.plotList[i].isCoast())
		# SCHRAMM REMOVE END
		
		#add bonuses due to player difficulty settings
		self.addHandicapBonus()
		# except Exception, e:
			# errorPopUp("PerfectWorld's starting plot finder has failed due to a rarely occuring bug, and this map likely has unfair starting locations. You may wish to quit this game and generate a new map.")
			# raise Exception, e

	def setupOldWorldAreaList(self):
		if mc.LandmassGenerator == 2:
			em = e2
		elif mc.LandmassGenerator == 3:
			em = eS
		else:
			em = e3
		gc = CyGlobalContext()
		#get official areas and make corresponding lists that determines old
		#world vs. new and also the pre-settled value.
		areas = CvMapGeneratorUtil.getAreas()
		areaOldWorld = list()
		for i in range(len(areas)):
			for pI in range(em.length):
				plot = CyMap().plotByIndex(pI)
				if plot.getArea() == areas[i].getID():
					if mc.AllowNewWorld and km.areaMap.data[pI] == km.newWorldID:
						areaOldWorld.append(False) #new world True = old world False
					else:
						areaOldWorld.append(True)
					break
		return areaOldWorld


	def getCityPotentialValue(self, x, y):
		gc = CyGlobalContext()
		numCityPlots = gc.getNUM_CITY_PLOTS()
		totalValue = 0
		totalFood  = 0
		start = CyMap().plot(x, y)
		if start.isWater():
			return -1, -1
		if start.isImpassable():
			return -1, -1

		#################################################
		## MongooseMod 3.5 BEGIN
		#################################################

		if start.isPeak():
			return -1, -1

		#################################################
		## MongooseMod 3.5 END
		#################################################

		#LM - Block invalid locations!
		terrainInfo = gc.getTerrainInfo(start.getTerrainType())
		if not terrainInfo.isFound() and (not terrainInfo.isFoundCoast() or not start.isCoastalLand()) and (not terrainInfo.isFoundFreshWater() or not start.isFreshWater()):
			return -1, -1
		featureEnum = start.getFeatureType()
		if featureEnum != FeatureTypes.NO_FEATURE:
			featureInfo = gc.getFeatureInfo(featureEnum)
			if featureInfo.isNoCity():
				return -1, -1
		#LM - Also block sucky locations unless there's a good feature present!
		base = terrainInfo.getYield(YieldTypes.YIELD_FOOD) + terrainInfo.getYield(YieldTypes.YIELD_PRODUCTION) + terrainInfo.getYield(YieldTypes.YIELD_COMMERCE)
		if featureEnum != FeatureTypes.NO_FEATURE:
			extra = featureInfo.getYieldChange(YieldTypes.YIELD_FOOD)
		else:
			extra = 0
		if base <= 0 and extra <= 0:
			return -1, -1

		cityPlotList = list()
		#The StartPlot class has a nifty function to determine salt water vs. fresh
		sPlot = StartPlot(x, y, 0)
		#noFoodPlots  = 0
		#lowFoodPlots = 0
		for i in range(numCityPlots):
			plot = plotCity(x, y, i)
			if not plot.isWater() and plot.getArea() != start.getArea():
				food, value = 0, 0
			elif plot.getX() == start.getX() and plot.getY() == start.getY():
				food, value = self.getCityPlotPotentialValueUncached(plot.getX(), plot.getY(), sPlot.isCoast())
			else:
				food, value = self.getPlotPotentialValue(plot.getX(), plot.getY(), sPlot.isCoast())
			totalFood += food
			#if food == 0:
			#	noFoodPlots  += 1
			#elif food == 1:
			#	lowFoodPlots += 1
			cPlot = CityPlot(food, value)
			cityPlotList.append(cPlot)
		#if noFoodPlots > 6 or lowFoodPlots + noFoodPlots > 12:
		#	return totalFood, 0
		usablePlots = totalFood / gc.getFOOD_CONSUMPTION_PER_POPULATION()
		cityPlotList.sort(lambda x, y:cmp(x.value, y.value))
		cityPlotList.reverse()
		#value is obviously limited to available food
		if usablePlots > numCityPlots:
			usablePlots = numCityPlots
		for i in range(usablePlots):
			cPlot = cityPlotList[i]
			totalValue += cPlot.value
		#LM - Removed redundant assignment.
		if sPlot.isCoast():
			totalValue = int(float(totalValue) * mc.CoastalCityValueBonus)
		#LM - Use isRiver, not isRiverSide!
		if start.isRiver():
			totalValue = int(float(totalValue) * mc.RiverCityValueBonus)
		#LM - Add small bonus for hill defense.
		if start.isHills():
			totalValue = int(float(totalValue) * mc.HillCityValueBonus)
		#LM - Add small bonus for starting on bonus.
		bonusEnum = start.getBonusType(TeamTypes.NO_TEAM)
		if bonusEnum != BonusTypes.NO_BONUS:
			bonusInfo = gc.getBonusInfo(bonusEnum)
			if bonusInfo.getBonusClassType() == gc.getInfoTypeForString("BONUSCLASS_WONDER") or bonusInfo.getBonusClassType() == gc.getInfoTypeForString("BONUSCLASS_RUSH") or bonusInfo.getBonusClassType() == gc.getInfoTypeForString("BONUSCLASS_MODERN"):
				totalValue = int(float(totalValue) * mc.StrategicBonusCityValueBonus)
			else:
				totalValue = int(float(totalValue) * mc.OtherBonusCityValueBonus)
		return totalFood, totalValue


	def getPlotPotentialValue(self, x, y, coastalCity):
		i = GetIndex(x, y)
		#LM - This included an extension of the "ignore lakes" TRAIN WRECK below.
		#CODE ERASED.
		if coastalCity:
			value = self.coastalValueList[i]
			food  = self.coastalFoodList[i]
		else:
			value = self.inlandValueList[i]
			food  = self.inlandFoodList[i]
		return food, value


	def getPlotPotentialValueUncached(self, x, y, coastalCity):
		plot = CyMap().plot(x, y)
		sPlot = StartPlot(x, y, 0)
		gc = CyGlobalContext()
		fPlains      = gc.getInfoTypeForString("TERRAIN_PLAINS")
		fFloodPlains = gc.getInfoTypeForString("FEATURE_FLOOD_PLAINS")
		#LM - Store highest era allowed for any of these things.
		if gc.getGame().getStartEra() < 5:
			eraLimit = 6
		else:
			eraLimit = 7
		#LM - Store most advanced route type that can be built within the allowed Era range.
		maxRoute = -1
		for n in range(gc.getNumRouteInfos()):
			for i in range(gc.getNumBuildInfos()):
				buildInfo = gc.getBuildInfo(i)
				if buildInfo.getRoute() == n:
					if buildInfo.getTechPrereq() == TechTypes.NO_TECH or gc.getTechInfo(buildInfo.getTechPrereq()).getEra() <= eraLimit:
						maxRoute = n
					break

		terrainEnum = plot.getTerrainType()
		terrainInfo = gc.getTerrainInfo(terrainEnum)
		featureEnum = plot.getFeatureType()
		featureInfo = gc.getFeatureInfo(featureEnum)

		#Get best bonus improvement score. Test tachnology era of bonus first, then test each improvement
		food       = plot.calculateBestNatureYield(YieldTypes.YIELD_FOOD,       TeamTypes.NO_TEAM)
		production = plot.calculateBestNatureYield(YieldTypes.YIELD_PRODUCTION, TeamTypes.NO_TEAM)
		commerce   = plot.calculateBestNatureYield(YieldTypes.YIELD_COMMERCE,   TeamTypes.NO_TEAM)
		#LM - Handle Plains-Floodplains (since it's a special case).
		# if featureEnum == fFloodPlains and terrainEnum == fPlains:
			# food -= 2
		#LM - Assume Lighthouse (since it's always one of the very first things a coastal city builds), and add in the VITAL extra food point from it.
		#But remember it doesn't apply on Sea Ice!
		if plot.isWater() and coastalCity and not plot.isImpassable():
			food += 1

		bonusEnum = plot.getBonusType(TeamTypes.NO_TEAM)
		bonusFood       = 0
		bonusProduction = 0
		bonusCommerce   = 0
		if bonusEnum != BonusTypes.NO_BONUS:
			bonusInfo = gc.getBonusInfo(bonusEnum)
			if bonusInfo.getTechReveal() == TechTypes.NO_TECH or gc.getTechInfo(bonusInfo.getTechReveal()).getEra() <= gc.getGame().getStartEra() + 1:
				food       += bonusInfo.getYieldChange(YieldTypes.YIELD_FOOD)
				production += bonusInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
				commerce   += bonusInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)
			elif gc.getTechInfo(bonusInfo.getTechReveal()).getEra() <= eraLimit:
				bonusFood       += bonusInfo.getYieldChange(YieldTypes.YIELD_FOOD)
				bonusProduction += bonusInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
				bonusCommerce   += bonusInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)
			else:
				bonusEnum = BonusTypes.NO_BONUS

		# improvementList = list()
		# for n in range(gc.getNumBuildInfos()):
			# #Test for improvement validity
			# buildInfo = gc.getBuildInfo(n)
			# impEnum = buildInfo.getImprovement()
			# if impEnum == ImprovementTypes.NO_IMPROVEMENT:
				# continue
			# impInfo = gc.getImprovementInfo(impEnum)
			# #LM - Add support for Towns and Mountain Villages, NOT JUST COTTAGES!!!
			# while impInfo.getImprovementUpgrade() != ImprovementTypes.NO_IMPROVEMENT:
				# impEnum = impInfo.getImprovementUpgrade()
				# impInfo = gc.getImprovementInfo(impEnum)

			# #some mods use improvements for other things, so if there's no tech requirement we still don't want it factored in.
			# #LM - Yeah, umm... WRONG! This is a disaster. It completely blocks feature removal builds (which the below code TRIES to use!)
			# #due to their empty main tech prereqs, as well as the Igloo and Snowman improvements.
			# #CODE ERASED.
			# #LM - Okay, I was wrong again. Blocking feature removal builds is FINE b/c they SUCK, and the below code was mainly trying to support
			# #the standard feature removal REQUIRED by most builds. Plus I block Igloo and Snowman further down anyway, so why not save some time.
			# #So yeah, umm... Oops. :)
			# #CODE RESTORED.
			# if buildInfo.getTechPrereq() == TechTypes.NO_TECH or gc.getTechInfo(buildInfo.getTechPrereq()).getEra() > eraLimit:
				# continue
			# #LM - I'm not even going to block water tile improvements for non-coastal cities, b/c even if a player both DOESN'T have, and will NEVER have,
			# #Workboat access to a non-coastal city's water tiles (VERY unlikely - start a war to get there if necessary!), we don't block land tiles that
			# #are across a channel and might ultimately end up under enemy control... Plus an ally may come along and place Fishing Nets for him anyway.
			# if plot.canHaveImprovement(impEnum, TeamTypes.NO_TEAM, True):
				# impFood       = plot.calculateImprovementYieldChange(impEnum, YieldTypes.YIELD_FOOD,       PlayerTypes.NO_PLAYER, False)
				# impProduction = plot.calculateImprovementYieldChange(impEnum, YieldTypes.YIELD_PRODUCTION, PlayerTypes.NO_PLAYER, False)
				# impCommerce   = plot.calculateImprovementYieldChange(impEnum, YieldTypes.YIELD_COMMERCE,   PlayerTypes.NO_PLAYER, False)
				# #That function will not find bonus yield changes for NO_PLAYER, much to my annoyance
				# if bonusEnum != BonusTypes.NO_BONUS:
					# impFood       += impInfo.getImprovementBonusYield(bonusEnum, YieldTypes.YIELD_FOOD)
					# impProduction += impInfo.getImprovementBonusYield(bonusEnum, YieldTypes.YIELD_PRODUCTION)
					# impCommerce   += impInfo.getImprovementBonusYield(bonusEnum, YieldTypes.YIELD_COMMERCE)
				# #LM - Assume irrigation (since it's very easy to get everywhere once you have Civil Service), and add in any extra yields from it.
				# #(bOptimal is false, so calculateImprovementYieldChange() didn't add anything.)
				# impFood       += impInfo.getIrrigatedYieldChange(YieldTypes.YIELD_FOOD)
				# impProduction += impInfo.getIrrigatedYieldChange(YieldTypes.YIELD_PRODUCTION)
				# impCommerce   += impInfo.getIrrigatedYieldChange(YieldTypes.YIELD_COMMERCE)
				# #LM - Add in extra yields from the most advanced route type that is unlocked up through the Era limit.
				# #(bOptimal is false and these plots don't have any routes already on them, so calculateImprovementYieldChange() didn't add anything.)
				# if maxRoute >= 0:
					# impFood       += impInfo.getRouteYieldChanges(maxRoute, YieldTypes.YIELD_FOOD)
					# impProduction += impInfo.getRouteYieldChanges(maxRoute, YieldTypes.YIELD_PRODUCTION)
					# impCommerce   += impInfo.getRouteYieldChanges(maxRoute, YieldTypes.YIELD_COMMERCE)
				# #LM - Undo later tech modifiers, and ALL civic modifiers, to the improvement, since calculateImprovementYieldChange()
				# #adds them in when called with NO_PLAYER, regardless of the bOptimal parameter.
				# for i in range(gc.getNumTechInfos()):
					# if gc.getTechInfo(i).getEra() > eraLimit:
						# impFood       -= impInfo.getTechYieldChanges(i, YieldTypes.YIELD_FOOD)
						# impProduction -= impInfo.getTechYieldChanges(i, YieldTypes.YIELD_PRODUCTION)
						# impCommerce   -= impInfo.getTechYieldChanges(i, YieldTypes.YIELD_COMMERCE)
				# for i in range(gc.getNumCivicInfos()):
					# civicInfo = gc.getCivicInfo(i)
					# impFood       -= civicInfo.getImprovementYieldChanges(impEnum, YieldTypes.YIELD_FOOD)
					# impProduction -= civicInfo.getImprovementYieldChanges(impEnum, YieldTypes.YIELD_PRODUCTION)
					# impCommerce   -= civicInfo.getImprovementYieldChanges(impEnum, YieldTypes.YIELD_COMMERCE)
				# #See if feature is removed, if so we must subtract the added yield from that feature
				# bProceed = True
				# if featureEnum != FeatureTypes.NO_FEATURE and buildInfo.isFeatureRemove(featureEnum):
					# if buildInfo.getFeatureTech(featureEnum) == TechTypes.NO_TECH or gc.getTechInfo(buildInfo.getFeatureTech(featureEnum)).getEra() <= gc.getGame().getStartEra() + 2:
						# #LM - Ceph's code was subtracting out the feature's extra river and hill yields EVEN IF THERE WAS NO RIVER OR HILL ON THE PLOT!!!
						# #It was ALSO not restoring the TERRAIN'S extra river and hill yields afterward, which are used when no feature is present.
						# #Wow, so many major bugs in this function...
						# impFood       -= featureInfo.getYieldChange(YieldTypes.YIELD_FOOD)
						# impProduction -= featureInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
						# impCommerce   -= featureInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)
						# if plot.isRiver():
							# impFood       -= featureInfo.getRiverYieldChange(YieldTypes.YIELD_FOOD)
							# impProduction -= featureInfo.getRiverYieldChange(YieldTypes.YIELD_PRODUCTION)
							# impCommerce   -= featureInfo.getRiverYieldChange(YieldTypes.YIELD_COMMERCE)
							# impFood       += terrainInfo.getRiverYieldChange(YieldTypes.YIELD_FOOD)
							# impProduction += terrainInfo.getRiverYieldChange(YieldTypes.YIELD_PRODUCTION)
							# impCommerce   += terrainInfo.getRiverYieldChange(YieldTypes.YIELD_COMMERCE)
						# if plot.isHills():
							# impFood       -= featureInfo.getHillsYieldChange(YieldTypes.YIELD_FOOD)
							# impProduction -= featureInfo.getHillsYieldChange(YieldTypes.YIELD_PRODUCTION)
							# impCommerce   -= featureInfo.getHillsYieldChange(YieldTypes.YIELD_COMMERCE)
							# impFood       += terrainInfo.getHillsYieldChange(YieldTypes.YIELD_FOOD)
							# impProduction += terrainInfo.getHillsYieldChange(YieldTypes.YIELD_PRODUCTION)
							# impCommerce   += terrainInfo.getHillsYieldChange(YieldTypes.YIELD_COMMERCE)
					# else:
						# bProceed = False
				# if bProceed:
					# imp = Improvement(impEnum, impFood, impProduction, impCommerce, 0)
					# improvementList.append(imp)
		# for i in range(len(improvementList)):
			# impFood       = improvementList[i].food       + food       + bonusFood
			# impProduction = improvementList[i].production + production + bonusProduction
			# impCommerce   = improvementList[i].commerce   + commerce   + bonusCommerce
			# impValue = (impFood * mc.FoodValue) + (impProduction * mc.ProductionValue) + (impCommerce * mc.CommerceValue)
			# #LM - Encourage Lush, Mushrooms, Floodplains, Oases, Sea Grass, Kelp, and early food resources here to differentiate them from tile improvements that add food!
			# if food >= 3:
				# impValue *= 2
			# #LM - Encourage Forest/Savanna-Plains-Hills and early production resources here to differentiate them from tile improvements that add production!
			# if production >= 3:
				# impValue *= 2
			# #LM - Encourage Oases, Coral, and early commerce resources here to differentiate them from tile improvements that add commerce!
			# if commerce >= 3:
				# impValue *= 2
			# #LM - Discourage coastal water when dealing with a non-coastal city, BUT LEAVE LAKES ALONE!!!
			# if not coastalCity and sPlot.isCoast():
				# impValue /= 2
			# #LM - Add small value for improvements with coughup chances.
			# impInfo = gc.getImprovementInfo(improvementList[i].e)
			# for n in range(gc.getNumBonusInfos()):
				# if impInfo.getImprovementBonusDiscoverRand(n) > 0:
					# impValue += (mc.ProductionValue / 2) + (mc.CommerceValue / 2)
					# break
			# #Food surplus makes the square much more valuable than if there is no food here.
			# #LM - Another CRITICAL BUGFIX!!! This code was using "food", which is the base yield of the tile, rather than "impFood", which is the final value that actually MATTERS.
			# #Since "food" is a constant from outside this loop, the result was value multiplication being always applied or never applied, regardless of the improvement under consideration.
			# if impFood > gc.getFOOD_CONSUMPTION_PER_POPULATION():
				# impValue *= 3
			# elif impFood == gc.getFOOD_CONSUMPTION_PER_POPULATION():
				# impValue *= 2
			# #LM - "Commerce / 2" is my standard rule for yield balance, and it allows the code to rule out Igloo and Snowman while allowing everything else.
			# elif impFood + impProduction + (impCommerce / 2) < 3:
				# impValue = 0
			# improvementList[i].value = impValue
		# if len(improvementList) > 0:
			# #sort all allowed improvement values to find the best
			# improvementList.sort(lambda x, y:cmp(x.value, y.value))
			# improvementList.reverse()
			# bestImp = improvementList[0]
			# #LM - And yet ANOTHER huge bug... I've lost count, lol. This code was ADDING bestImp's yields to the base yields, but bestImp already INCLUDED the base yields!!!
			# #The result was a VERY messed up final value calculation below. None of this is necessary at all though; since the calculation is the same, just use bestImp's values directly.
			# return bestImp.food, bestImp.value

		#Try to avoid included water food resources for non-coastal starts. It confuses the AI.
		#LM - Yeah, umm, WRONG! This is a TRAIN WRECK!!! It completely blocks lakes which have HUGE base values, and even then, coastal tiles can
		#be useful to non-coastal cities even WITHOUT any tile improvements or coastal buildings, especially with features or resources present.
		#CODE ERASED.

		#LM - Now we have to support the case where no valid improvements were found (even though it'll probably never happen, sigh).
		value = ((food + bonusFood) * mc.FoodValue) + ((production + bonusProduction) * mc.ProductionValue) + ((commerce + bonusCommerce) * mc.CommerceValue)
		if food >= 3:
			value *= 2
		if production >= 3:
			value *= 2
		if commerce >= 3:
			value *= 2
		if not coastalCity and sPlot.isCoast():
			value /= 2
		food += bonusFood
		if food > gc.getFOOD_CONSUMPTION_PER_POPULATION():
			value *= 3
		elif food == gc.getFOOD_CONSUMPTION_PER_POPULATION():
			value *= 2
		elif food + (production + bonusProduction) + ((commerce + bonusCommerce) / 2) < 3:
			value = 0
		return food, value


	#LM - We need a whole new version of the function specifically for city plots, because they have different rules for calculating yields (and no tile improvements either).
	def getCityPlotPotentialValueUncached(self, x, y, coastalCity):
		plot = CyMap().plot(x, y)
		gc = CyGlobalContext()
		#fMushrooms   = gc.getInfoTypeForString("FEATURE_MUSHROOMS")
		fFloodPlains = gc.getInfoTypeForString("FEATURE_FLOOD_PLAINS")
		if gc.getGame().getStartEra() < 5:
			eraLimit = 6
		else:
			eraLimit = 7

		terrainEnum = plot.getTerrainType()
		terrainInfo = gc.getTerrainInfo(terrainEnum)
		featureEnum = plot.getFeatureType()
		featureInfo = gc.getFeatureInfo(featureEnum)
		bonusEnum   = plot.getBonusType(TeamTypes.NO_TEAM)
		bonusInfo   = gc.getBonusInfo(bonusEnum)

		#LM - Get base value, then subtract out ALL feature and resource effects.
		food       = plot.calculateBestNatureYield(YieldTypes.YIELD_FOOD,       TeamTypes.NO_TEAM)
		production = plot.calculateBestNatureYield(YieldTypes.YIELD_PRODUCTION, TeamTypes.NO_TEAM)
		commerce   = plot.calculateBestNatureYield(YieldTypes.YIELD_COMMERCE,   TeamTypes.NO_TEAM)
		bonusFood       = 0
		bonusProduction = 0
		bonusCommerce   = 0
		if featureEnum != FeatureTypes.NO_FEATURE:
			food       -= featureInfo.getYieldChange(YieldTypes.YIELD_FOOD)
			production -= featureInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
			commerce   -= featureInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)
			if plot.isRiver():
				food       -= featureInfo.getRiverYieldChange(YieldTypes.YIELD_FOOD)
				production -= featureInfo.getRiverYieldChange(YieldTypes.YIELD_PRODUCTION)
				commerce   -= featureInfo.getRiverYieldChange(YieldTypes.YIELD_COMMERCE)
				food       += terrainInfo.getRiverYieldChange(YieldTypes.YIELD_FOOD)
				production += terrainInfo.getRiverYieldChange(YieldTypes.YIELD_PRODUCTION)
				commerce   += terrainInfo.getRiverYieldChange(YieldTypes.YIELD_COMMERCE)
			if plot.isHills():
				food       -= featureInfo.getHillsYieldChange(YieldTypes.YIELD_FOOD)
				production -= featureInfo.getHillsYieldChange(YieldTypes.YIELD_PRODUCTION)
				commerce   -= featureInfo.getHillsYieldChange(YieldTypes.YIELD_COMMERCE)
				food       += terrainInfo.getHillsYieldChange(YieldTypes.YIELD_FOOD)
				production += terrainInfo.getHillsYieldChange(YieldTypes.YIELD_PRODUCTION)
				commerce   += terrainInfo.getHillsYieldChange(YieldTypes.YIELD_COMMERCE)
		if bonusEnum != BonusTypes.NO_BONUS:
			food       -= bonusInfo.getYieldChange(YieldTypes.YIELD_FOOD)
			production -= bonusInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
			commerce   -= bonusInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)

		#LM - Apply city minimum effects, then add permanent features and visible resources back in on top.
		food       = max(food,       gc.getYieldInfo(YieldTypes.YIELD_FOOD).getMinCity())
		production = max(production, gc.getYieldInfo(YieldTypes.YIELD_PRODUCTION).getMinCity())
		commerce   += gc.getYieldInfo(YieldTypes.YIELD_COMMERCE).getMinCity()
		# if featureEnum == fMushrooms:
			# food       += featureInfo.getYieldChange(YieldTypes.YIELD_FOOD)
			# production += featureInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
			# commerce   += featureInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)
			# if plot.isRiver():
				# food       -= terrainInfo.getRiverYieldChange(YieldTypes.YIELD_FOOD)
				# production -= terrainInfo.getRiverYieldChange(YieldTypes.YIELD_PRODUCTION)
				# commerce   -= terrainInfo.getRiverYieldChange(YieldTypes.YIELD_COMMERCE)
				# food       += featureInfo.getRiverYieldChange(YieldTypes.YIELD_FOOD)
				# production += featureInfo.getRiverYieldChange(YieldTypes.YIELD_PRODUCTION)
				# commerce   += featureInfo.getRiverYieldChange(YieldTypes.YIELD_COMMERCE)
			# if plot.isHills():
				# food       -= terrainInfo.getHillsYieldChange(YieldTypes.YIELD_FOOD)
				# production -= terrainInfo.getHillsYieldChange(YieldTypes.YIELD_PRODUCTION)
				# commerce   -= terrainInfo.getHillsYieldChange(YieldTypes.YIELD_COMMERCE)
				# food       += featureInfo.getHillsYieldChange(YieldTypes.YIELD_FOOD)
				# production += featureInfo.getHillsYieldChange(YieldTypes.YIELD_PRODUCTION)
				# commerce   += featureInfo.getHillsYieldChange(YieldTypes.YIELD_COMMERCE)
		if featureEnum == fFloodPlains:
			food += 1
		if bonusEnum != BonusTypes.NO_BONUS:
			if bonusInfo.getTechReveal() == TechTypes.NO_TECH or gc.getTechInfo(bonusInfo.getTechReveal()).getEra() <= gc.getGame().getStartEra() + 1:
				food       += bonusInfo.getYieldChange(YieldTypes.YIELD_FOOD)
				production += bonusInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
				commerce   += bonusInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)
			elif gc.getTechInfo(bonusInfo.getTechReveal()).getEra() <= eraLimit:
				bonusFood       += bonusInfo.getYieldChange(YieldTypes.YIELD_FOOD)
				bonusProduction += bonusInfo.getYieldChange(YieldTypes.YIELD_PRODUCTION)
				bonusCommerce   += bonusInfo.getYieldChange(YieldTypes.YIELD_COMMERCE)

		#LM - Now calculate tile value the same way as in getPlotPotentialValueUncached().
		value = ((food + bonusFood) * mc.FoodValue) + ((production + bonusProduction) * mc.ProductionValue) + ((commerce + bonusCommerce) * mc.CommerceValue)
		if food >= 3:
			value *= 2
		if production >= 3:
			value *= 2
		if commerce >= 3:
			value *= 2
		food += bonusFood
		if food > gc.getFOOD_CONSUMPTION_PER_POPULATION():
			value *= 3
		elif food == gc.getFOOD_CONSUMPTION_PER_POPULATION():
			value *= 2
		elif food + (production + bonusProduction) + ((commerce + bonusCommerce) / 2) < 3:
			value = 0
		return food, value


	def boostCityPlotValue(self, x, y, bonuses, isCoastalCity):
		mapGen = CyMapGenerator()
		food, value = self.getCityPotentialValue(x, y)
		gc = CyGlobalContext()
		numCityPlots = gc.getNUM_CITY_PLOTS()
		#Shuffle the bonus order so that different cities have different preferences for bonuses
		bonusList = list()
		numBonuses = gc.getNumBonusInfos()
		for i in range(numBonuses):
			bonusList.append(i)
		shuffledBonuses = list()
		for i in range(numBonuses):
			n = PRand.randint(0, len(bonusList) - 1)
			shuffledBonuses.append(bonusList[n])
			del bonusList[n]
		if len(shuffledBonuses) != numBonuses:
			raise ValueError, "Bad bonus shuffle. Learn 2 shuffle."
		bonusCount = 0
		#Do this process in 3 passes for each yield type
		yields = []
		yields.append(YieldTypes.YIELD_PRODUCTION)
		yields.append(YieldTypes.YIELD_COMMERCE)
		yields.append(YieldTypes.YIELD_FOOD)
		#NEW CODE - Fuyu
		allowBonusWonderClass = (PRand.random() < mc.allowWonderBonusChance)
		plotList = []
		for i in range(numCityPlots):
			plotList.append(plotCity(x, y, i))
		plotList = ShuffleList(plotList)
		for n in range(len(yields) * bonuses + 1):
			for plot in plotList:
				#NEW CODE - LM
				if bonusCount >= bonuses:
					return
				if plot.getX() == x and plot.getY() == y:
					continue
				if plot.isWater() and not isCoastalCity:
					continue
				if not plot.isWater() and CyMap().plot(x, y).getArea() != plot.getArea():
					continue
				if plot.getBonusType(TeamTypes.NO_TEAM) != BonusTypes.NO_BONUS:
					continue
				food, value = self.getCityPotentialValue(x, y)
				#NEW CODE - Fuyu
				currentYield = yields[(n + bonusCount) % (len(yields))]
				#switch to food if food is needed
				usablePlots = food / gc.getFOOD_CONSUMPTION_PER_POPULATION()
				if usablePlots <= numCityPlots / 2:
					currentYield = YieldTypes.YIELD_FOOD
				#temporarily remove any feature
				featureEnum = plot.getFeatureType()
				if featureEnum != FeatureTypes.NO_FEATURE:
					featureVariety = plot.getFeatureVariety()
					plot.setFeatureType(FeatureTypes.NO_FEATURE, -1)
				for b in range(numBonuses):
					bonusEnum = shuffledBonuses[b]
					bonusInfo = gc.getBonusInfo(bonusEnum)
					if not bonusInfo.isNormalize():
						continue
					if bonusInfo.getYieldChange(currentYield) < 1:
						continue
					#NEW CODE - Fuyu/LM
					if bonusInfo.getTechReveal() != TechTypes.NO_TECH and gc.getTechInfo(bonusInfo.getTechReveal()).getEra() > gc.getGame().getStartEra() + 1:
						continue
					if not bp.PlotCanHaveBonus(plot, bonusEnum, False, False):
						if not PRand.random() < mc.ignoreAreaRestrictionChance:
							continue
						if not bp.PlotCanHaveBonus(plot, bonusEnum, False, True):
							continue
					if bonusInfo.getBonusClassType() == gc.getInfoTypeForString("BONUSCLASS_WONDER") or bonusInfo.getBonusClassType() == gc.getInfoTypeForString("BONUSCLASS_RUSH") or bonusInfo.getBonusClassType() == gc.getInfoTypeForString("BONUSCLASS_MODERN"):
						if not allowBonusWonderClass:
							continue
						else:
							allowBonusWonderClass = False
					plot.setBonusType(bonusEnum)
					bonusCount += 1
					break
				#restore the feature if possible
				if featureEnum != FeatureTypes.NO_FEATURE:
					bonusInfo = gc.getBonusInfo(plot.getBonusType(TeamTypes.NO_TEAM))
					if bonusInfo == None or bonusInfo.isFeature(featureEnum):
						plot.setFeatureType(featureEnum, featureVariety)


	def ensureMinimumHills(self, x, y):
		gc = CyGlobalContext()
		hillsFound = 0
		peaksFound = 0
		badFeaturesFound = 0
		plotList = []
		for i in range(gc.getNUM_CITY_PLOTS()):
			plot = plotCity(x, y, i)
			featureInfo = gc.getFeatureInfo(plot.getFeatureType())
			if plot.getX() == x and plot.getY() == y:
				#remove bad feature on start but don't count it.
				if featureInfo != None:
					totalYield = 0
					for yi in range(YieldTypes.NUM_YIELD_TYPES):
						totalYield += featureInfo.getYieldChange(YieldTypes(yi))
					if totalYield <= 0:#bad feature
						plot.setFeatureType(FeatureTypes.NO_FEATURE, -1)
				continue
			if plot.getPlotType() == PlotTypes.PLOT_HILLS and CyMap().plot(x, y).getArea() == plot.getArea():
				hillsFound += 1
			if plot.getPlotType() == PlotTypes.PLOT_PEAK:
				peaksFound += 1
			if featureInfo != None:
				#now count the bad features
				totalYield = 0
				for yi in range(YieldTypes.NUM_YIELD_TYPES):
					totalYield += featureInfo.getYieldChange(YieldTypes(yi))
				if totalYield <= 0:#bad feature
					badFeaturesFound += 1
			if plot.isWater():
				continue
			if plot.getBonusType(TeamTypes.NO_TEAM) != BonusTypes.NO_BONUS:
				continue
			plotList.append(plot)
		plotList = ShuffleList(plotList)
		#ensure maximum number of peaks
		if peaksFound > mc.MaxPeaksInFC:
			for plot in plotList:
				if peaksFound == mc.MaxPeaksInFC:
					break
				if plot.getPlotType() == PlotTypes.PLOT_PEAK:
					plot.setPlotType(PlotTypes.PLOT_HILLS, True, True)
					if plot.getArea() == CyMap().plot(x, y).getArea():
						hillsFound += 1
					peaksFound -= 1
		#Ensure minimum number of hills
		hillsNeeded = mc.MinHillsInFC - hillsFound
		if hillsNeeded > 0:
			for plot in plotList:
				if hillsNeeded <= 0:
					break
				featureInfo = gc.getFeatureInfo(plot.getFeatureType())
				requiresFlatlands = (featureInfo != None and featureInfo.isRequiresFlatlands())
				bonusInfo = gc.getBonusInfo(plot.getBonusType(TeamTypes.NO_TEAM))
				if plot.getPlotType() != PlotTypes.PLOT_HILLS and plot.getArea() == CyMap().plot(x, y).getArea() and bonusInfo == None and not requiresFlatlands:
					plot.setPlotType(PlotTypes.PLOT_HILLS, True, True)
					hillsNeeded -= 1
			if hillsNeeded > 0:
				for plot in plotList:
					if plot.getPlotType() != PlotTypes.PLOT_HILLS and plot.getArea() == CyMap().plot(x, y).getArea() and (bonusInfo == None or not bonusInfo.isRequiresFlatlands()):
						plot.setPlotType(PlotTypes.PLOT_HILLS, True, True)
						hillsNeeded -= 1
						if requiresFlatlands:
							plot.setFeatureType(FeatureTypes.NO_FEATURE, -1)
		#ensure maximum number of bad features
		badFeaturesToRemove = badFeaturesFound - mc.MaxBadFeaturesInFC
		if badFeaturesToRemove > 0:
			#remove half from flatlands, the rest from hills
			badFeaturesToRemoveFromFlatlands = badFeaturesToRemove / 2 + badFeaturesToRemove % 2
			badFeaturesToRemove -= badFeaturesToRemoveFromFlatlands
			for plot in plotList:
				if badFeaturesToRemoveFromFlatlands <= 0 and badFeaturesToRemove <= 0:
					break
				featureEnum = plot.getFeatureType()
				featureInfo = gc.getFeatureInfo(featureEnum)
				bonusEnum = plot.getBonusType(TeamTypes.NO_TEAM)
				if featureInfo != None:
					totalYield = 0
					for yi in range(YieldTypes.NUM_YIELD_TYPES):
						totalYield += featureInfo.getYieldChange(YieldTypes(yi))
					if totalYield <= 0:#bad feature
						if plot.getPlotType() == PlotTypes.PLOT_LAND and badFeaturesToRemoveFromFlatlands > 0:
							badFeaturesToRemoveFromFlatlands -= 1
						if plot.getPlotType() == PlotTypes.PLOT_HILLS and badFeaturesToRemove > 0:
							badFeaturesToRemove -= 1
						plot.setFeatureType(FeatureTypes.NO_FEATURE, -1)
						if (bonusEnum != BonusTypes.NO_BONUS and not bp.PlotCanHaveBonus(plot, bonusEnum, True, True)):
							badFeaturesToRemove += 1
							plot.setFeatureType(featureEnum, -1)
			#if there are not enough hills or flatlands, there will be leftovers
			badFeaturesToRemove += badFeaturesToRemoveFromFlatlands
			for plot in plotList:
				if badFeaturesToRemove <= 0:
					break
				featureInfo = gc.getFeatureInfo(plot.getFeatureType())
				if featureInfo != None:
					totalYield = 0
					for yi in range(YieldTypes.NUM_YIELD_TYPES):
						totalYield += featureInfo.getYieldChange(YieldTypes(yi))
					if totalYield <= 0:#bad feature
						badFeaturesToRemove -= 1
						plot.setFeatureType(FeatureTypes.NO_FEATURE, -1)


	def addHandicapBonus(self):
		gc = CyGlobalContext()
		for ePlayer in range(gc.getMAX_CIV_PLAYERS()):
			player = gc.getPlayer(ePlayer)
			if player.isEverAlive() and player.isHuman():
				eHandicap = player.getHandicapType()
				startPlot = player.getStartingPlot()
				sPlot = StartPlot(startPlot.getX(),startPlot.getY(), 0)
				if eHandicap == gc.getInfoTypeForString("HANDICAP_SETTLER"):
					if mc.SettlerBonus > 0:
						print "Human player at Settler difficulty, adding %d resources" % mc.SettlerBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.SettlerBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_CHIEFTAIN"):
					if mc.ChieftainBonus > 0:
						print "Human player at Chieftain difficulty, adding %d resources" % mc.ChieftainBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.ChieftainBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_WARLORD"):
					if mc.WarlordBonus > 0:
						print "Human player at Warlord difficulty, adding %d resources" % mc.WarlordBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.WarlordBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_NOBLE"):
					if mc.NobleBonus > 0:
						print "Human player at Noble difficulty, adding %d resources" % mc.NobleBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.NobleBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_PRINCE"):
					if mc.PrinceBonus > 0:
						print "Human player at Prince difficulty, adding %d resources" % mc.PrinceBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.PrinceBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_MONARCH"):
					if mc.MonarchBonus > 0:
						print "Human player at Monarch difficulty, adding %d resources" % mc.MonarchBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.MonarchBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_EMPEROR"):
					if mc.EmperorBonus > 0:
						print "Human player at Emperor difficulty, adding %d resources" % mc.EmperorBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.EmperorBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_IMMORTAL"):
					if mc.ImmortalBonus > 0:
						print "Human player at Immortal difficulty, adding %d resources" % mc.ImmortalBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.ImmortalBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_DEITY"):
					if mc.DeityBonus > 0:
						print "Human player at Deity Difficulty, adding %d resources" % mc.DeityBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.DeityBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_SUNRISE_SWORDFISH"):
					if mc.SunriseSwordfishBonus > 0:
						print "Human player at TwilightLlama Difficulty, adding %d resources" % mc.SunriseSwordfishBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.SunriseSwordfishBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_TWILIGHT_LLAMA"):
					if mc.TwilightLlamaBonus > 0:
						print "Human player at TwilightLlama Difficulty, adding %d resources" % mc.TwilightLlamaBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.TwilightLlamaBonus, sPlot.isCoast())
				elif eHandicap == gc.getInfoTypeForString("HANDICAP_DARK_MONGOOSE"):
					if mc.DarkMongooseBonus > 0:
						print "Human player at DarkMongoose Difficulty, adding %d resources" % mc.DarkMongooseBonus
						self.boostCityPlotValue(startPlot.getX(), startPlot.getY(), mc.DarkMongooseBonus,  sPlot.isCoast())

class CityPlot:
	def __init__(self, food, value):
		self.food  = food
		self.value = value

class Improvement:
	def __init__(self, e, food, production, commerce, value):
		self.e = e
		self.food       = food
		self.production = production
		self.commerce   = commerce
		self.value      = value

class StartingArea:
	def __init__(self, areaID):
		self.areaID = areaID
		self.plotList   = list()
		self.playerList = list()
		self.distanceTable = array('i')
		self.rawValue = 0
		self.CalculatePlotList()
		self.idealNumberOfPlayers = 0


	def CalculatePlotList(self):
		gc = CyGlobalContext()
		for y in range(mc.height):
			for x in range(mc.width):
				plot = CyMap().plot(x, y)
				if plot.getArea() == self.areaID:
					food, value = sf.getCityPotentialValue(x, y)
					#don't place a city on top of a bonus
					#LM - Why completely rule out great tiles that could possibly be the only valid locations in their areas?!
					#I actually recommend a small BONUS to the value (no pun intended, lol), due to the protection from pillaging it affords.
					#This is not the right place to apply it, though!
					#CODE MOVED.

					#LM - If the game starts well before mountain crossing is unlocked, prevent starting locations from being walled-off in small pockets.
					if gc.getGame().getStartEra() < 3:
						if sf.peakMap.getAreaByID(sf.peakMap.data[GetIndex(x, y)]).size < sf.iMinIslandSize:
							value = 0
					#LM - Invalid locations are given a value of -1, which is blocked. Highly undesirable but technically valid locations are given a value of 0
					#which is also blocked, with any landmass overflows now handled above. I've left the values separate anyway though, in case they're ever used.
					if value > 0:
						startPlot = StartPlot(x, y, value)
						if plot.isWater():
							raise ValueError, "potential start plot is water!"
						self.plotList.append(startPlot)
		#Sort plots by local value
		self.plotList.sort(lambda x, y: cmp(x.localValue, y.localValue))
		#To save time and space let's get rid of some of the lesser plots
		#LM - Let's not. (You run a high risk of eliminating perfectly good low-value plots that are the only places to put cities in certain areas.)
		#LM - Hmm, apparently this is really important for masking out sucky regions. Instead or removing it, let's increase the cull percent from 2/3 to 3/4! ;)
		cull = (len(self.plotList) * 3) / 4
		for i in range(cull):
			del self.plotList[0]

		#You now should be able to eliminate more plots by sorting high to low and
		#having the best plot eat plots within 3 squares, then same for next, etc.
		self.plotList.reverse()
		numPlots = len(self.plotList)
		for n in range(numPlots):
			#At some point the length of plot list will be much shorter than at
			#the beginning of the loop, so it can never end normally
			if n >= len(self.plotList) - 1:
				break
			x = self.plotList[n].x
			y = self.plotList[n].y
			for yy in range(y - 3, y + 4):
				for xx in range(x - 3, x + 4):
					#LM - Easier to avoid the self-evaluation case here than down below.
					if xx == x and yy == y:
						continue
					#LM - Don't eat the outside corners! Cities there actually have less overlap (2) than the ones 4 tiles away in a cardinal line (3).
					if abs(xx - x) == 3 and abs(yy - y) == 3:
						continue
					#LM - Obey the mapscript wrap globals, don't ignore them!!!
					if mc.WrapX:
						xx = xx % mc.width
					elif xx < 0 or xx >= mc.width:
						continue
					if mc.WrapY:
						yy = yy % mc.height
					elif yy < 0 or yy >= mc.height:
						continue
					#LM - Search from n + 1, rather than n, to save time.
					for m in range(n + 1, len(self.plotList)):
						#LM - Just break when you find the target entry, it's a lot faster! Sheesh...
						if self.plotList[m].x == xx and self.plotList[m].y == yy:
							del self.plotList[m]
							break
		print "Number of final plots in areaID = %(a)3d is %(p)5d" % {"a":self.areaID, "p":len(self.plotList)}
		#At this point we should have a list of the very best places
		#to build cities on this continent. Now we need a table with
		#the distance from each city to every other city
		#Create distance table
		for i in range(len(self.plotList) * len(self.plotList)):
			self.distanceTable.append(-1) #LM - I think he meant -1 instead of -11, lol :)
		#Fill distance table
		for n in range(len(self.plotList)):
			#While were already looping lets calculate the raw value
			self.rawValue += self.plotList[n].localValue
			avgDistance = 0
			for m in range(n, len(self.plotList)):
				nPlot = CyMap().plot(self.plotList[n].x, self.plotList[n].y)
				mPlot = CyMap().plot(self.plotList[m].x, self.plotList[m].y)
				CyMap().resetPathDistance()
				distance = CyMap().calculatePathDistance(nPlot, mPlot)
				#If path fails try reversing it
				self.distanceTable[n * len(self.plotList) + m] = distance
				self.distanceTable[m * len(self.plotList) + n] = distance
				avgDistance += distance
			self.plotList[n].avgDistance = avgDistance


	def FindStartingPlots(self):
		gc = CyGlobalContext()
		numPlayers = len(self.playerList)
		if numPlayers <= 0:
			return
		avgDistanceList = list()
		for i in range(len(self.plotList)):
			avgDistanceList.append(self.plotList[i])
		#Make sure first guy starts on the end and not in the middle, otherwise if
		#there are two players one will start on the middle and the other on the end
		avgDistanceList.sort(lambda x, y:cmp(x.avgDistance, y.avgDistance))
		avgDistanceList.reverse()
		#First place players as far as possible away from each other
		#Place the first player
		avgDistanceList[0].vacant = False
		for i in range(1, numPlayers):
			distanceList = list()
			for n in range(len(self.plotList)):
				if self.plotList[n].vacant:
					minDistance = -1
					for m in range(len(self.plotList)):
						if not self.plotList[m].vacant:
							ii = n * len(self.plotList) + m
							distance = self.distanceTable[ii]
							if distance < minDistance or minDistance == -1:
								minDistance = distance
					self.plotList[n].nearestStart = minDistance
					distanceList.append(self.plotList[n])
			#Find biggest nearestStart and place a start there
			distanceList.sort(lambda x, y:cmp(x.nearestStart, y.nearestStart))
			distanceList.reverse()
			distanceList[0].vacant = False
		self.CalculateStartingPlotValues()
		#Now place all starting positions
		n = 0
		for m in range(len(self.plotList)):
			if not self.plotList[m].vacant:
				sPlot = CyMap().plot(self.plotList[m].x, self.plotList[m].y)
				if sPlot.isWater():
					raise ValueError, "Start plot is water!"
				sPlot.setImprovementType(gc.getInfoTypeForString("NO_IMPROVEMENT"))
				playerID = self.playerList[n]
				player = gc.getPlayer(playerID)
				sPlot.setStartingPlot(True)
				player.setStartingPlot(sPlot, True)
				n += 1


	def CalculateStartingPlotValues(self):
		numPlots = len(self.plotList)
		for n in range(numPlots):
			self.plotList[n].owner = -1
			self.plotList[n].totalValue = 0
		for n in range(numPlots):
			if self.plotList[n].vacant:
				continue
			#LM - Removed redundant assignment.
			self.plotList[n].numberOfOwnedCities = 0
			for m in range(numPlots):
				i = n * numPlots + m
				nDistance = self.distanceTable[i]
				if nDistance == -1:
					leastDistance = False
				else:
					leastDistance = True #Being optimistic, prove me wrong
				for p in range(numPlots):
					if p == n or self.plotList[p].vacant:
						continue
					ii = p * numPlots + m
					pDistance = self.distanceTable[ii]
					if pDistance > -1 and pDistance <= nDistance:
						leastDistance = False #Proven wrong
						break
				if leastDistance:
					self.plotList[n].totalValue += self.plotList[m].localValue
					self.plotList[n].numberOfOwnedCities += 1
					self.plotList[m].owner = self.plotList[n]
					self.plotList[m].distanceToOwner = nDistance


	def getDistance(self, x, y, dx, dy):
		xx = x - dx
		if abs(xx) > mc.width / 2:
			xx = mc.width - abs(xx)
		distance = max(abs(xx), abs(y - dy))
		return distance

class StartPlot:
	def __init__(self, x, y, localValue):
		self.x = x
		self.y = y
		self.localValue = localValue
		self.totalValue = 0
		self.numberOfOwnedCities = 0
		self.distanceToOwner = -1
		self.nearestStart = -1
		self.vacant = True
		self.owner = None
		self.avgDistance = 0


	def isCoast(self):
		plot = CyMap().plot(self.x, self.y)
		waterArea = plot.waterArea()
		if waterArea.isNone() or waterArea.isLake(): 
			return False
		return True


	def isRiverSide(self):
		plot = CyMap().plot(self.x, self.y)
		return plot.isRiverSide()


	def plot(self):
		return CyMap().plot(self.x, self.y)


	def copy(self):
		cp = StartPlot(self.x, self.y, self.localValue)
		cp.totalValue          = self.totalValue
		cp.numberOfOwnedCities = self.numberOfOwnedCities
		cp.distanceToOwner     = self.distanceToOwner
		cp.nearestStart        = self.nearestStart
		cp.vacant              = self.vacant
		cp.owner               = self.owner
		cp.avgDistance         = self.avgDistance
		return cp


	def __str__(self):
		linestring = "x=%(x)3d,y=%(y)3d,localValue=%(lv)6d,totalValue =%(tv)6d, nearestStart=%(ad)6d, coastalCity=%(cc)d" % \
		{"x":self.x,"y":self.y,"lv":self.localValue,"tv":self.totalValue,"ad":self.nearestStart,"cc":self.isCoast()}
		return linestring

sf = StartingPlotFinder()

###############################################################################
## Required DLL Tie-in Functions (Mapscript Template)
###############################################################################

def getDescription():
	return "Official Civ4 Port of Civ5's PerfectWorld 3, with new Perlin Noise landmass generator and new climate system. River, Lake, Feature and Resource placement remain unchanged from PerfectWorld 2, with updated Sea Ice placement. This version includes support for MongooseMod's custom WorldSizes, Peaks, Features and Resources, adds Flood Plains on Plains, and doesn't allow invalid resources to be placed in Forests. It also uses the DLL's starting plot evaluator, which runs much faster and includes a lot of BetterAI work by Fuyu and others."

def getNumCustomMapOptions():
	mc.initialize()
	return 8

def getCustomMapOptionName(argsList):
		optionID = argsList[0]
		if optionID == 0:
			return "Sea Level:"
		elif optionID == 1:
			return "Landmasses:"
		elif optionID == 2:
			return "Mountains:"
		elif optionID == 3:
			return "Climate:"
		elif optionID == 4:
			return "Rivers:"
		elif optionID == 5:
			return "Pangaeas:"
		elif optionID == 6:
			return "World Wrap:"
		elif optionID == 7:
			return "Start:"
		return u""

def getNumCustomMapOptionValues(argsList):
		optionID = argsList[0]
		if optionID == 0:
			return 5
		elif optionID == 1:
			return 4
		elif optionID == 2:
			return 2
		elif optionID == 3:
			return 3
		elif optionID == 4:
			return 3
		elif optionID == 5:
			return 2
		elif optionID == 6:
			return 3
		elif optionID == 7:
			return 2
		return 0

def getCustomMapOptionDescAt(argsList):
	optionID    = argsList[0]
	selectionID = argsList[1]
	if optionID == 0:
		if selectionID == 0:
			return "Normal"
		elif selectionID == 1:
			return "Low Tide"
		elif selectionID == 2:
			return "High Tide"
		elif selectionID == 3:
			return "Land Ho!"
		else:
			return "Water World"
	elif optionID == 1:
		if selectionID == 0:
			return "PerfectWorld 3"
		elif selectionID == 1:
			return "PerfectWorld 3 (Hex Grid)"
		elif selectionID == 2:
			return "PerfectWorld 2"
		else:
			return "PerfectWorld S"
	elif optionID == 2:
		if selectionID == 0:
			return "Neighbor Slope"
		else:
			return "Absolute Height"
	elif optionID == 3:
		if selectionID == 0:
			return "PerfectWorld S"
		elif selectionID == 1:
			return "PerfectWorld 3"
		else:
			return "PerfectWorld 2"
	elif optionID == 4:
		if selectionID == 0:
			return "Default SDK"
		elif selectionID == 1:
			return "PerfectWorld 2"
		else:
			return "PerfectWorld S"
	elif optionID == 5:
		if selectionID == 0:
			return "Break"
		else:
			return "Allow"
	elif optionID == 6:
		if selectionID == 0:
			return "Cylindrical"
		elif selectionID == 1:
			return "Toroidal"
		else:
			return "Flat"
	elif optionID == 7:
		if selectionID == 0:
			return "Everywhere"
		else:
			return "Old World Only"
	return u""
	
def getCustomMapOptionDefault(argsList):
	[iOption] = argsList
	option_defaults = {
		0:	0,
		1:	3,
		2:	0,
		3:  0,
		4:  2,
		5:  1,
		6:  0,
		7:  1
		}
	return option_defaults[iOption]

def isRandomCustomMapOption(argsList):
	return False

def isAdvancedMap():
	return False

def isClimateMap():
	return False

def isSeaLevelMap():
	return False

def beforeInit():
	mc.initInGameOptions()
	
def getGridSize(argsList):
	grid_sizes = {
		WorldSizeTypes.WORLDSIZE_DUEL:					(12,  8),
		WorldSizeTypes.WORLDSIZE_TINY:					(15, 10),
		WorldSizeTypes.WORLDSIZE_SMALL:					(18, 12),
		WorldSizeTypes.WORLDSIZE_STANDARD:				(24, 16),
		WorldSizeTypes.WORLDSIZE_LARGE:					(30, 20),
		WorldSizeTypes.WORLDSIZE_HUGE:					(36, 24),
		#WorldSizeTypes.WORLDSIZE_ENORMOUS_MONGOOSE:		(42, 28),
		#WorldSizeTypes.WORLDSIZE_PLANETARY_MONGOOSE:	(54, 36)
	}
	if (argsList[0] == -1): # (-1,) is passed to function on loads
			return []
	[eWorldSize] = argsList
	return grid_sizes[eWorldSize]
	
def getTopLatitude():
	return 90
	
def getBottomLatitude():
	return -90

def getWrapX():
	return mc.WrapX

def getWrapY():
	return mc.WrapY

def generatePlotTypes():
	print ""
	print "====================="
	print "Generating Plot Types"
	print "====================="
	gc = CyGlobalContext()
	map = gc.getMap()
	mc.width  = map.getGridWidth()
	mc.height = map.getGridHeight()
	PRand.seed()
	if mc.LandmassGenerator == 2:
		mc.minimumMeteorSize = (1 + int(round(float(mc.hmWidth) / float(mc.width)))) * 3
		em = e2
		em.initialize(mc.hmWidth, mc.hmHeight, mc.WrapX, mc.WrapY)
		em.PerformTectonics()
		em.GenerateElevationMap()
		em.CombineMaps()
		em.CalculateSeaLevel()
		em.FillInLakes()
		em.AddWaterBands()
	elif mc.LandmassGenerator == 3:
		em = eS
		em.initialize(mc.width,   mc.height,   mc.WrapX, mc.WrapY)
		em.GenerateElevationMap()
	else:
		em = e3
		if mc.ClimateSystem <= 1:
			em.initialize(mc.width,   mc.height,   mc.WrapX, mc.WrapY)
		else:
			mc.minimumMeteorSize = (1 + int(round(float(mc.hmWidth) / float(mc.width)))) * 3
			em.initialize(mc.hmWidth, mc.hmHeight, mc.WrapX, mc.WrapY)
		em.GenerateElevationMap()
		em.FillInLakes()
	pb.breakPangaeas()
	tm.initialize()
	tm.GeneratePlotMap()
	if mc.ClimateSystem == 0:
		cs.GenerateTemperatureMap()
		cs.GenerateRainfallMap()
	elif mc.ClimateSystem == 1:
		c3.GenerateTemperatureMap()
		c3.GenerateRainfallMap()
		rm.GenerateRiverMap()
	else:
		c2.CreateClimateMaps()
		rm.GenerateRiverMap()
	if mc.LandmassGenerator == 2 or mc.ClimateSystem == 2:
		ShrinkMaps()
	tm.GenerateTerrainMap()
	km.GenerateContinentMap()
	plotTypes = [PlotTypes.PLOT_OCEAN] * em.length
	for i in range(em.length):
		mapLoc = tm.pData[i]
		if mapLoc == mc.PEAK:
			plotTypes[i] = PlotTypes.PLOT_PEAK
		elif mapLoc == mc.HILLS:
			plotTypes[i] = PlotTypes.PLOT_HILLS
		elif mapLoc == mc.LAND:
			plotTypes[i] = PlotTypes.PLOT_LAND
	return plotTypes

def generateTerrainTypes():
	print "========================"
	print "Generating Terrain Types"
	print "========================"
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	gc = CyGlobalContext()
	iGrass      = gc.getInfoTypeForString("TERRAIN_GRASS")
	iMarsh      = gc.getInfoTypeForString("TERRAIN_MARSH")
	iPlains     = gc.getInfoTypeForString("TERRAIN_PLAINS")
	iDesert     = gc.getInfoTypeForString("TERRAIN_DESERT")
	iTundra     = gc.getInfoTypeForString("TERRAIN_TUNDRA")
	iIce        = gc.getInfoTypeForString("TERRAIN_SNOW")
	iCoast      = gc.getInfoTypeForString("TERRAIN_COAST")
	iOcean      = gc.getInfoTypeForString("TERRAIN_OCEAN")
	terrainTypes = [0] * em.length
	for i in range(em.length):
		if tm.tData[i] == mc.OCEAN:
			terrainTypes[i] = iOcean
		elif tm.tData[i] == mc.COAST:
			terrainTypes[i] = iCoast
		elif tm.tData[i] == mc.GRASS:
			terrainTypes[i] = iGrass
		elif tm.tData[i] == mc.PLAINS:
			terrainTypes[i] = iPlains
		elif tm.tData[i] == mc.TUNDRA:
			terrainTypes[i] = iTundra
		elif tm.tData[i] == mc.ICE:
			terrainTypes[i] = iIce
		elif tm.tData[i] == mc.DESERT:
			terrainTypes[i] = iDesert
		elif tm.tData[i] == mc.MARSH:
			terrainTypes[i] = iMarsh
	return terrainTypes

def placeRiversInPlot(x, y):
	gc = CyGlobalContext()
	pmap = gc.getMap()
	plot = pmap.plot(x, y)
	if mc.RiverGenerator < 2:
		#NE
		ii = GetIndex(x, y + 1)
		if ii >= 0 and rm.riverMap[ii] == mc.S:
			plot.setWOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_SOUTH)
		#SW
		ii = GetIndex(x - 1, y)
		if ii >= 0 and rm.riverMap[ii] == mc.E:
			plot.setNOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_EAST)
		#SE
		ii = GetIndex(x, y)
		if rm.riverMap[ii] == mc.N:
			plot.setWOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_NORTH)
		elif rm.riverMap[ii] == mc.W:
			plot.setNOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_WEST)
	else:
		#NE
		ii = GetIndex(x, y)
		if ii >= 0 and cs.riverMap[ii] == mc.S:
			plot.setWOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_SOUTH)
			plot.setRiverID(cs.basinID[ii])
		#NW
		ii = GetIndex(x, y-1)
		if cs.riverMap[ii] == mc.W:
			plot.setNOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_WEST)
			plot.setRiverID(cs.basinID[ii])
		#SW
		ii = GetIndex(x - 1, y-1)
		if ii >= 0 and cs.riverMap[ii] == mc.E:
			plot.setNOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_EAST)
			plot.setRiverID(cs.basinID[ii])
		#SE
		ii = GetIndex(x, y-1)
		if cs.riverMap[ii] == mc.N:
			plot.setWOfRiver(True, CardinalDirectionTypes.CARDINALDIRECTION_NORTH)
			plot.setRiverID(cs.basinID[ii])

def cleanUpLake(x, y):
	'''
	This function examines a lake area and removes ugly surrounding rivers. Any
	river that is flowing away from the lake, or alongside the lake will be
	removed. This function also returns a list of riverID's that flow into the
	lake.
	'''
	gc = CyGlobalContext()
	mmap = gc.getMap()
	riversIntoLake = list()
	plot = mmap.plot(x, y + 1) #North
	if plot != 0 and plot.isNOfRiver():
		plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_SOUTH:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot = mmap.plot(x - 1, y) #West
	if plot != 0 and plot.isWOfRiver():
		plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_EAST:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot = mmap.plot(x + 1, y) #East
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_WEST:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot = mmap.plot(x, y - 1) #South
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_NORTH:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot = mmap.plot(x - 1, y + 1) #Northwest
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_SOUTH:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_EAST:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot = mmap.plot(x + 1, y + 1) #Northeast
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_WEST:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot = mmap.plot(x - 1, y - 1) #Southhwest
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_NORTH:
			riversIntoLake.append(plot.getRiverID())
		else:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	#Southeast plot is not relevant
	return riversIntoLake

def replaceRivers(x, y):
	'''
	This function replaces rivers to update the river crossings after a lake or
	channel is placed at X,Y. There had been a long standing problem where water tiles
	added after a river were causing graphical glitches and incorrect river rules
	due to not updating the river crossings.
	'''
	gc = CyGlobalContext()
	mmap = gc.getMap()
	plot = mmap.plot(x, y + 1) #North
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_SOUTH:
			#setting the river to what it already is will be ignored by the dll,
			#so it must be unset and then set again.
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setWOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_SOUTH)
	plot = mmap.plot(x - 1, y) #West
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_EAST:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setNOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_EAST)
	plot = mmap.plot(x + 1, y) #East
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_WEST:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setNOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_WEST)
	plot = mmap.plot(x, y - 1) #South
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_NORTH:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setWOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_NORTH)
	plot = mmap.plot(x - 1, y + 1) #Northwest
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_SOUTH:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setWOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_SOUTH)
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_EAST:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setNOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_EAST)
	plot = mmap.plot(x + 1, y + 1) #Northeast
	if plot != 0 and plot.isNOfRiver():
		if plot.getRiverWEDirection() == CardinalDirectionTypes.CARDINALDIRECTION_WEST:
			plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setNOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_WEST)
	plot = mmap.plot(x - 1, y - 1) #Southhwest
	#Southeast plot is not relevant
	if plot != 0 and plot.isWOfRiver():
		if plot.getRiverNSDirection() == CardinalDirectionTypes.CARDINALDIRECTION_NORTH:
			plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
			plot.setWOfRiver(True,  CardinalDirectionTypes.CARDINALDIRECTION_NORTH)

def makeHarbor(x, y, oceanMap):
	'''
	It looks bad to have a lake, fed by a river, sitting right next to the coast.
	This function tries to minimize that occurance by replacing it with a
	natural harbor, which looks much better.
	'''
	oceanID = oceanMap.getOceanID()
	i = oceanMap.getIndex(x, y)
	if oceanMap.data[i] != oceanID:
		return
	#N
	ii = oceanMap.getIndex(x, y + 2)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		makeChannel(x, y + 1)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#S
	ii = oceanMap.getIndex(x, y - 2)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		makeChannel(x, y - 1)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#E
	ii = oceanMap.getIndex(x + 2, y)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		makeChannel(x + 1, y)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#W
	ii = oceanMap.getIndex(x - 2, y)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		makeChannel(x - 1, y)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#NW
	ii = oceanMap.getIndex(x - 1, y + 1)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		if PRand.randint(0, 1) == 0:
			makeChannel(x - 1, y)
		else:
			makeChannel(x, y + 1)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#SE
	ii = oceanMap.getIndex(x + 1, y - 1)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		if PRand.randint(0, 1) == 0:
			makeChannel(x + 1, y)
		else:
			makeChannel(x, y - 1)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#NE
	ii = oceanMap.getIndex(x + 1, y + 1)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		if PRand.randint(0, 1) == 0:
			makeChannel(x, y + 1)
		else:
			makeChannel(x + 1, y)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()
	#SW
	ii = oceanMap.getIndex(x - 1, y - 1)
	if ii >= 0 and oceanMap.getAreaByID(oceanMap.data[ii]).water and oceanMap.data[ii] != oceanID:
		if PRand.randint(0, 1) == 0:
			makeChannel(x, y - 1)
		else:
			makeChannel(x - 1, y)
		oceanMap.defineAreas(isWaterMatch)
		oceanID = oceanMap.getOceanID()

def makeChannel(x, y):
	gc = CyGlobalContext()
	mmap = gc.getMap()
	plot = mmap.plot(x, y)
	cleanUpLake(x, y)
	plot.setPlotType(PlotTypes.PLOT_OCEAN, True, True)
	plot.setRiverID(-1)
	plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
	replaceRivers(x, y)
	i = GetIndex(x, y)
	tm.pData[i] = mc.WATER
	tm.tData[i] = mc.COAST

def expandLake(x, y, riversIntoLake, oceanMap):
	class LakePlot:
		def __init__(self, x, y, altitude):
			self.x = x
			self.y = y
			self.altitude = altitude
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	gc = CyGlobalContext()
	mmap = gc.getMap()
	lakePlots = list()
	lakeNeighbors = list()
	i = oceanMap.getIndex(x, y)
	if tm.tData[i] == mc.DESERT:
		desertModifier = mc.DesertLakeModifier
	else:
		desertModifier = 1.0
	if mc.ClimateSystem <= 1:
		lakeSize = max(3, int(rm.drainageMap[i] * mc.LakeSizePerDrainage3 * desertModifier))
	else:
		lakeSize = max(3, int(rm.drainageMap[i] * mc.LakeSizePerDrainage2 * desertModifier))
	start = LakePlot(x, y, em.data[i])
	lakeNeighbors.append(start)
	while lakeSize > 0 and len(lakeNeighbors) > 0:
		lakeNeighbors.sort(lambda x, y:cmp(x.altitude, y.altitude))
		currentLakePlot = lakeNeighbors[0]
		del lakeNeighbors[0]
		lakePlots.append(currentLakePlot)
		plot = mmap.plot(currentLakePlot.x, currentLakePlot.y)
		#if you are erasing a river to make a lake, make the lake smaller
		if plot.isNOfRiver() or plot.isWOfRiver():
			lakeSize -= 1
		makeChannel(currentLakePlot.x, currentLakePlot.y)
		#Add valid neighbors to lakeNeighbors
		for direction in range(1, 5):
			xx, yy = GetNeighbor(currentLakePlot.x, currentLakePlot.y, direction)
			ii = oceanMap.getIndex(xx, yy)
			if ii >= 0:
				#if this neighbor is in water area, then quit
				areaID = oceanMap.data[ii]
				if areaID == 0:
					raise ValueError, "areaID = 0 while generating lakes. This is a bug"
				for n in range(len(oceanMap.areaList)):
					if oceanMap.areaList[n].ID == areaID:
						if oceanMap.areaList[n].water:
							return
				if rm.riverMap[ii] != mc.L and not mmap.plot(xx, yy).isWater():
					lakeNeighbors.append(LakePlot(xx, yy, em.data[ii]))
		lakeSize -= 1

def addLakes():
	gc = CyGlobalContext()
	mmap = gc.getMap()

	if mc.RiverGenerator > 0:
		for y in range(mc.height):
			for x in range(mc.width):
				plot = mmap.plot(x, y)
				plot.setRiverID(-1)
				plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
				plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
		for y in range(mc.height):
			for x in range(mc.width):
				placeRiversInPlot(x, y)

	if mc.RiverGenerator < 2:
		oceanMap = AreaMap(mc.width, mc.height, True, True)
		oceanMap.defineAreas(isWaterMatch)
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				if rm.flowMap[i] == mc.L:
					riversIntoLake = cleanUpLake(x, y)
					plot = mmap.plot(x, y)
					if len(riversIntoLake) > 0:
						expandLake(x, y, riversIntoLake, oceanMap)
					else:
						#no lake here, but in that case there should be no rivers either
						plot.setRiverID(-1)
						plot.setNOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
						plot.setWOfRiver(False, CardinalDirectionTypes.NO_CARDINALDIRECTION)
		oceanMap.defineAreas(isWaterMatch)
		for y in range(mc.height):
			for x in range(mc.width):
				i = GetIndex(x, y)
				makeHarbor(x, y, oceanMap)

def addFeatures():
	print "========================"
	print "Generating Feature Types"
	print "========================"
	gc = CyGlobalContext()
	mmap = gc.getMap()
	if mc.LandmassGenerator == 2:
		em = e2
	elif mc.LandmassGenerator == 3:
		em = eS
	else:
		em = e3
	if mc.ClimateSystem == 0:
		cm = cs
	elif mc.ClimateSystem == 1:
		cm = c3
	else:
		cm = c2
	fForest        = gc.getInfoTypeForString("FEATURE_FOREST")
	# fBamboo        = gc.getInfoTypeForString("FEATURE_BAMBOO")
	fJungle        = gc.getInfoTypeForString("FEATURE_JUNGLE")
	fSwamp         = gc.getInfoTypeForString("FEATURE_SWAMP")
	fFloodPlains   = gc.getInfoTypeForString("FEATURE_FLOOD_PLAINS")
	fOasis         = gc.getInfoTypeForString("FEATURE_OASIS")
	fKelp          = gc.getInfoTypeForString("FEATURE_KELP")
	fIsland      = gc.getInfoTypeForString("FEATURE_ISLAND")
	fIslandNorth = gc.getInfoTypeForString("FEATURE_ISLAND_NORTH")
	
	fHotsprings   = gc.getInfoTypeForString("FEATURE_HOTSPRINGS")
	fSavannah    = gc.getInfoTypeForString("FEATURE_SAVANNA")
	fScrub       = gc.getInfoTypeForString("FEATURE_SCRUB")
	fCoral       = gc.getInfoTypeForString("FEATURE_CORALREEF")
	fReef        = gc.getInfoTypeForString("FEATURE_REEF")
	
	FORESTLEAFY     = 0
	FORESTEVERGREEN = 1
	FORESTSNOWY     = 2

	print "Forest"
	forestTiles  = []
	forestLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if tm.tData[i] == mc.PLAINS and cm.RainfallMap.data[i] >= tm.forestRainfall and tm.pData[i] != mc.PEAK:
				forestTiles.append(em.data[i])
				forestLength += 1
	deciduousHeight = FindValueFromPercent(forestTiles, forestLength, mc.DeciduousPercent, True)
	tundraNeighbours  = []
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if (tm.tData[i] == mc.PLAINS or tm.tData[i] == mc.GRASS) and cm.RainfallMap.data[i] >= tm.forestRainfall and tm.pData[i] != mc.PEAK:
				for direction in range(1, 9):
					xx, yy = GetNeighbor(x, y, direction)
					ii = GetHmIndex(xx, yy)
					if ii >= 0 and tm.tData[ii] == mc.TUNDRA and tm.pData[ii] != mc.PEAK:
						tundraNeighbours.append(cm.TemperatureMap.data[i])
	deciduousTemp = max(tundraNeighbours)
	print "Taiga"
	taigaTiles  = []
	taigaLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if tm.tData[i] == mc.TUNDRA and tm.pData[i] != mc.PEAK:
				taigaTiles.append(cm.RainfallMap.data[i])
				taigaLength += 1
	taigaRain = FindValueFromPercent(taigaTiles, taigaLength, mc.TaigaPercent, True)
	print "Savannah"
	savannahTiles  = []
	savannahLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if tm.tData[i] == mc.PLAINS and cm.RainfallMap.data[i] >= tm.forestRainfall and tm.pData[i] != mc.PEAK:
				savannahTiles.append(cm.RainfallMap.data[i])
				savannahLength += 1
	savannahRain = FindValueFromPercent(savannahTiles, savannahLength, mc.SavannahPercent, False)
	print "Swamp"
	marshTiles  = []
	marshLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if tm.tData[i] == mc.MARSH:
				marshTiles.append(cm.RainfallMap.data[i])
				marshLength += 1
	swampRainfall = FindValueFromPercent(marshTiles, marshLength, mc.SwampPercent, True)
	print "Plains-Floodplains"
	plainsTiles  = []
	plainsLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if mmap.plot(x, y).isRiver() and tm.tData[i] == mc.PLAINS and tm.pData[i] == mc.LAND:
				plainsTiles.append(cm.RainfallMap.data[i])
				plainsLength += 1
	floodplainsRainfall = FindValueFromPercent(plainsTiles, plainsLength, mc.PlainsFloodplainsPercent, True)
	print "Grass-Floodplains"
	grassTiles  = []
	grassLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if mmap.plot(x, y).isRiver() and tm.tData[i] == mc.GRASS and tm.pData[i] == mc.LAND:
				grassTiles.append(cm.RainfallMap.data[i])
				grassLength += 1
	floodplainsGrassRainfall = FindValueFromPercent(grassTiles, grassLength, mc.GrassFloodplainsPercent, True)
	# print "Oasis"
	# desertTiles  = []
	# desertLength = 0
	# for y in range(mc.height):
		# for x in range(mc.width):
			# i = GetIndex(x, y)
			# if tm.tData[i] == mc.DESERT and tm.pData[i] == mc.LAND:
				# valid = True
				# for direction in range(1, 9):
					# xx, yy = GetNeighbor(x, y, direction)
					# ii = GetIndex(xx, yy)
					# if ii >= 0 and tm.tData[ii] != mc.DESERT:
						# valid = False
						# break
				# if valid:
					# desertTiles.append(cm.RainfallMap.data[i])
					# desertLength += 1
	# oasisRainfall = FindValueFromPercent(desertTiles, desertLength, mc.OasisPercent, False)
	print "Scrub"
	desertTiles = []
	desertLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if not(mmap.plot(x, y).isRiver()) and tm.tData[i] == mc.DESERT and tm.pData[i] != mc.PEAK:
				desertTiles.append(cm.RainfallMap.data[i])
				desertLength += 1
	scrubRainfall = FindValueFromPercent(desertTiles, desertLength, mc.ScrubPercent, True)
	print "Peaks"
	peakTiles = []
	peakLength = 0
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			if tm.pData[i] == mc.PEAK:
				peakTiles.append(em.data[i])
				peakLength += 1
	treeLine = FindValueFromPercent(peakTiles, peakLength, mc.minBarePeaks, True)
	print "Archipelagos"
	# link close islands/continents with archipelagos
	islandsMap = AreaMap(mc.width, mc.height, True, True)
	islandsMap.defineAreas(isWaterMatch)
	for y in range(mc.height):
		for x in range(mc.width):
			i = GetIndex(x, y)
			
	
	# create an x,y list, shuffle, then for() through them
	
	createIce()
	listForest = [0] * em.length
	for i in ShuffleList(range(em.length)):
		x = i%em.width
		y = int(i/em.width)
		lat = em.GetLatitudeForY(y)
		set = False
		plot = mmap.plot(x, y)
		# Grass Features
		if not set and tm.tData[i] == mc.GRASS and tm.pData[i] != mc.PEAK:
			if plot.isRiver() and tm.pData[i] == mc.LAND and cm.RainfallMap.data[i] > floodplainsGrassRainfall:
				plot.setFeatureType(fFloodPlains, 0)
				set = True
			elif cm.RainfallMap.data[i] >= tm.forestRainfall:
				if cm.TemperatureMap.data[i] >= tm.jungleTemp and PRand.random() < mc.MaxTreeChance:
					plot.setFeatureType(fJungle, 0)
					listForest[i] = 1
					set = True
				else:
					if (plot.isRiver() and PRand.random() < mc.MaxRiverTreeChance) or ( not(plot.isRiver()) and PRand.random() < mc.MaxTreeChance):
						if cm.TemperatureMap.data[i] > deciduousTemp:
							plot.setFeatureType(fForest, FORESTLEAFY)
							listForest[i] = 1
						else:
							plot.setFeatureType(fForest, FORESTEVERGREEN)
							listForest[i] = 1
						set = True
		# Plains Features
		if not set and tm.tData[i] == mc.PLAINS and tm.pData[i] != mc.PEAK:
			if plot.isRiver() and tm.pData[i] == mc.LAND and cm.RainfallMap.data[i] > floodplainsRainfall:
				plot.setFeatureType(fFloodPlains, 0)
				set = True
			if not set and cm.RainfallMap.data[i] >= tm.forestRainfall:
				if (plot.isRiver() and PRand.random() < mc.MaxRiverTreeChance) or ( not(plot.isRiver()) and PRand.random() < mc.MaxTreeChance):
					if em.data[i] >= deciduousHeight:
						if cm.TemperatureMap.data[i] >= tm.jungleTemp:
							plot.setFeatureType(fForest, FORESTLEAFY)
							listForest[i] = 1
						else:
							plot.setFeatureType(fForest, FORESTEVERGREEN)
							listForest[i] = 1
					elif cm.RainfallMap.data[i] <= savannahRain:
						plot.setFeatureType(fSavannah, 0)
					else:
						if cm.TemperatureMap.data[i] > deciduousTemp:
							plot.setFeatureType(fForest, FORESTLEAFY)
							listForest[i] = 1
						else:
							plot.setFeatureType(fForest, FORESTEVERGREEN)
							listForest[i] = 1
					set = True
		# Desert Features
		if not set and tm.tData[i] == mc.DESERT and tm.pData[i] == mc.LAND:
			if plot.isRiver():
				plot.setFeatureType(fFloodPlains, 0)
				set = True
			if not set and cm.RainfallMap.data[i] >= scrubRainfall:
				plot.setFeatureType(fScrub, 0)
				set = True
			if not set and PRand.random() < mc.OasisChance and not mmap.plot(x, y).isRiver():
				valid = True
				for direction in range(1, 9):
					xx, yy = GetNeighbor(x, y, direction)
					ii = GetIndex(xx, yy)
					if ii >= 0 and tm.tData[ii] != mc.DESERT:
						valid = False
						break
				if valid:
					for yy in range(y - 2, y + 3):
						for xx in range(x - 2, x + 3):
							surPlot = mmap.plot(xx, yy)
							if surPlot != 0 and surPlot.getFeatureType() == fOasis:
								valid = False
								break
						if not valid:
							break
				if valid:
					plot.setFeatureType(fOasis, 0)
					set = True
		# Tundra Features
		if not set and tm.tData[i] == mc.TUNDRA and tm.pData[i] != mc.PEAK:
			if cm.RainfallMap.data[i] >= swampRainfall and tm.pData[i] == mc.LAND:
				plot.setFeatureType(fSwamp, 0)
				set = True
			if not set and cm.RainfallMap.data[i] >= taigaRain:
				if (plot.isRiver() and PRand.random() < mc.MaxRiverTreeChance) or ( not(plot.isRiver()) and PRand.random() < mc.MaxTreeChance):
					plot.setFeatureType(fForest, FORESTSNOWY)
					listForest[i] = 1
					set = True
			if not set and PRand.random() < mc.HotspringsChance:
				valid = True
				for direction in range(1, 9):
					xx, yy = GetNeighbor(x, y, direction)
					ii = GetIndex(xx, yy)
					if ii >= 0 and not (tm.tData[ii] == mc.ICE or tm.tData[ii] == mc.TUNDRA):
						valid = False
						break
				if valid:
					for yy in range(y - 2, y + 3):
						for xx in range(x - 2, x + 3):
							surPlot = mmap.plot(xx, yy)
							if surPlot != 0 and surPlot.getFeatureType() == fHotsprings:
								valid = False
								break
						if not valid:
							break
				if valid:
					plot.setFeatureType(fHotsprings, 0)
					set = True
		# Snow Features
		if not set and tm.tData[i] == mc.ICE and tm.pData[i] != mc.PEAK:
			if not set and PRand.random() < mc.HotspringsChance:
				valid = True
				for direction in range(1, 9):
					xx, yy = GetNeighbor(x, y, direction)
					ii = GetIndex(xx, yy)
					if ii >= 0 and not (tm.tData[ii] == mc.ICE or tm.tData[ii] == mc.TUNDRA):
						valid = False
						break
				if valid:
					for yy in range(y - 2, y + 3):
						for xx in range(x - 2, x + 3):
							surPlot = mmap.plot(xx, yy)
							if surPlot != 0 and surPlot.getFeatureType() == fHotsprings:
								valid = False
								break
						if not valid:
							break
				if valid:
					plot.setFeatureType(fHotsprings, 0)
					set = True
		# Marsh Features
		if not set and tm.tData[i] == mc.MARSH and tm.pData[i] != mc.PEAK:
			if cm.TemperatureMap.data[i] >= tm.tundraTemp and cm.RainfallMap.data[i] >= swampRainfall and tm.pData[i] == mc.LAND:
				plot.setFeatureType(fSwamp, 0)
				set = True
			if not set and cm.RainfallMap.data[i] >= tm.forestRainfall and cm.TemperatureMap.data[i] >= tm.jungleTemp and PRand.random() < mc.MaxTreeChance:
				plot.setFeatureType(fJungle, 0)
				listForest[i] = 1
				set = True
			if not set and cm.RainfallMap.data[i] >= tm.forestRainfall and PRand.random() < mc.MaxTreeChance:
				if cm.TemperatureMap.data[i] >= tm.tundraTemp:
					if cm.TemperatureMap.data[i] > deciduousTemp:
						plot.setFeatureType(fForest, FORESTLEAFY)
						listForest[i] = 1
					else:
						plot.setFeatureType(fForest, FORESTEVERGREEN)
						listForest[i] = 1
				else:
					plot.setFeatureType(fForest, FORESTSNOWY)
					listForest[i] = 1
				set = True
		# Coast Features
		if not set and tm.tData[i] == mc.COAST:
			selfID = islandsMap.data[i]
			neighbour1id = selfID
			archip = False
			for direction in range(1, 9):
				xx, yy = GetNeighbor(x, y, direction)
				ii = GetIndex(xx, yy)
				id = islandsMap.data[ii]
				if selfID == neighbour1id:
					if not id == selfID:
						neighbour1id = id
				else:
					if not (id == neighbour1id or id == selfID):
						archip = True
						break
			if abs(lat) <= 69 and (PRand.random() < mc.IslandChance or (archip and (PRand.random() < mc.IslandChanceArchipelago))):
				plot.setFeatureType(fIsland, 0)
				set = True
			elif abs(lat) > 69 and (PRand.random() < mc.IslandChance or (archip and (PRand.random() < mc.IslandChanceArchipelago))):
				plot.setFeatureType(fIslandNorth, 0)
				set = True
			elif abs(lat) < 80 and PRand.random() < mc.SeaGrassChance:
				plot.setFeatureType(fKelp, 0)
				set = True
			elif abs(lat) <= 30 and PRand.random() < mc.CoralChance:
				plot.setFeatureType(fCoral, 0)
				set = True
			elif abs(lat) <= 90 and PRand.random() < mc.ReefChance:
				plot.setFeatureType(fReef, 0)
				set = True
	
	# spread some forests onto peaks
	for i in ShuffleList(range(em.length)):
		x = i%em.width
		y = int(i/em.width)
		lat = em.GetLatitudeForY(y)
		set = False
		plot = mmap.plot(x, y)
		if tm.pData[i] == mc.PEAK and em.data[i] < treeLine:
			numForest = 0
			for direction in range(1, 9):
				xx, yy = GetNeighbor(x, y, direction)
				ii = GetIndex(xx, yy)
				if ii >= 0 and listForest[ii]>0:
					numForest += 1
			if PRand.random() < mc.MountainForestChance*float(numForest):
				if cm.TemperatureMap.data[i] >= tm.jungleTemp:
					plot.setFeatureType(fJungle, 0)
				elif cm.TemperatureMap.data[i] >= deciduousTemp:
						plot.setFeatureType(fForest, FORESTLEAFY)
				elif cm.TemperatureMap.data[i] >= tm.tundraTemp:
					plot.setFeatureType(fForest, FORESTEVERGREEN)
				else:
					plot.setFeatureType(fForest, FORESTSNOWY)

def createIce():
	gc = CyGlobalContext()
	mmap = gc.getMap()
	featureSeaIce = gc.getInfoTypeForString("FEATURE_ICE")
	if mc.ClimateSystem == 0:
		cm = cs
		iceTemp = 0.25
	elif mc.ClimateSystem == 1:
		cm = c3
		iceTemp = 0.25
	else:
		cm = c2
		iceTemp = 0.4
	worldSize = gc.getMap().getWorldSize()
	if worldSize == 0:
		thickness = 3  #/ 8  = 0.375
	elif worldSize == 1:
		thickness = 4  #/ 10 = 0.4
	elif worldSize == 2:
		thickness = 5  #/ 12 = 0.4167
	elif worldSize == 3:
		thickness = 6  #/ 16 = 0.375
	elif worldSize == 4:
		thickness = 8  #/ 20 = 0.4
	elif worldSize == 5:
		thickness = 10 #/ 24 = 0.4167
	elif worldSize == 6:
		thickness = 11 #/ 28 = 0.393
	else:
		thickness = 14 #/ 36 = 0.389
	if mc.WrapY:
		iceChance    = 0.5
		iceReduction = 0.3 / (thickness - 1)
	else:
		iceChance    = 1.0
		iceReduction = 0.6 / (thickness - 1)
	for y in range(thickness * 2):
		for x in range(mc.width):
			i = GetIndex(x, y)
			plot = mmap.plot(x, y)
			if plot.isWater() and cm.TemperatureMap.data[i] < iceTemp and PRand.random() < iceChance:
				plot.setFeatureType(featureSeaIce, 0)
		iceChance -= iceReduction
	if mc.WrapY:
		iceChance = 0.5
	else:
		iceChance = 1.0
	for y in range(mc.height - 1, (mc.height - 1) - (thickness * 2), -1):
		for x in range(mc.width):
			i = GetIndex(x, y)
			plot = mmap.plot(x, y)
			if plot.isWater() and cm.TemperatureMap.data[i] < iceTemp and PRand.random() < iceChance:
				plot.setFeatureType(featureSeaIce, 0)
		iceChance -= iceReduction

def addBonuses():
	bp.AddBonuses()

def assignStartingPlots():
	sf.SetStartingPlots()
	


'''
#This doesn't work with my river system so it is disabled. Some civs
#might start without a river. Boo hoo.
def normalizeAddRiver():
	return
def normalizeAddLakes():
	return
'''
def normalizeAddGoodTerrain():
	return
def normalizeRemoveBadTerrain():
	return
def normalizeRemoveBadFeatures():
	return
def normalizeAddFoodBonuses():
	return
def normalizeAddExtras():
	return
def normalizeRemovePeaks():
	return