from CvPythonExtensions import *
import BugUtil
import WidgetUtil
import CvUtil
import ScreenInput
import CvScreenEnums
import string
import CvScreensInterface
import math
import AttitudeUtil

# globals
gc = CyGlobalContext()
ArtFileMgr = CyArtFileMgr()
localText = CyTranslator()
currentPage = 0


class CvDiplomacyMission:
	"Diplomacy Management Screen"

	def __init__(self, screenId):
		self.W_SCREEN = 1024
		self.H_SCREEN = 768
		self.CIVS_PER_PAGE = 10

		self.sortingMethod = "Score"
		
		self.dropdownHandlers = []

		#WidgetUtil.createWidget("DIPLOMACY_DROPDOWN_WIDGET")

	def getScreen(self):
		return CyGInterfaceScreen("DiplomacyMission", CvScreenEnums.DIPLOMACY_MISSION) 

	def hideScreen(self):
		screen = self.getScreen()
		screen.hideScreen()

	def update(self, fDelta):
		return None

	def getScreenWidth(self):
		screen = self.getScreen()
		if screen.getXResolution() < 1400:
			return screen.getXResolution() - 20
		else:
			return screen.getXResolution() - 100

	def getScreenStartX(self):
		screen = self.getScreen()
		if screen.getXResolution() < 1400:
			return 10
		else:
			return 50

	# Screen construction function
	def interfaceScreen(self):
		
		# Create a new screen
		screen = self.getScreen()

		self.W_SCREEN = self.getScreenWidth()

		screen.setRenderInterfaceOnly(True)
		screen.setDimensions(self.getScreenStartX(), screen.centerY(0) - 75, self.W_SCREEN, self.H_SCREEN)
		screen.showScreen(PopupStates.POPUPSTATE_IMMEDIATE, False)
		screen.showWindowBackground(False)

		screen.addPanel( "DiplomacyMissionBG", u"", u"", True, False, 0, 0, self.W_SCREEN, self.H_SCREEN, PanelStyles.PANEL_STYLE_MAIN )
		screen.setText("DiplomacyMissionExit", "DiplomacyMissionBG",  u"<font=3b>" + localText.getText("TXT_KEY_PEDIA_SCREEN_EXIT", ()).upper() + u"</font>", CvUtil.FONT_RIGHT_JUSTIFY, self.W_SCREEN - 25, self.H_SCREEN - 30, -0.1, FontTypes.TITLE_FONT, WidgetTypes.WIDGET_CLOSE_SCREEN, -1, -1 )

		screen.addPanel("DiplomacyMissionLeftPanel", u"", u"", True, True, 15, 50, self.W_SCREEN / 2 - 15, self.H_SCREEN - 90, PanelStyles.PANEL_STYLE_STANDARD )
		screen.addPanel("DiplomacyMissionRightPanel", u"", u"", True, True, 10 + self.W_SCREEN / 2, 50, self.W_SCREEN / 2 - 30, self.H_SCREEN - 90, PanelStyles.PANEL_STYLE_STANDARD )

		screen.setLabel("DiplomacyMissionTitle", "DiplomacyMissionBG", u"<font=4b>" + BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_TITLE", "Diplomatic Relations Manager").upper() + u"</font>", CvUtil.FONT_LEFT_JUSTIFY, self.W_SCREEN / 2 - 100, 8, 0, FontTypes.TITLE_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1 )

		BugUtil.debug("Creating Inputs for Diplo Manager")

		screen.setImageButton("DiplomacyMission_PrevPage", ArtFileMgr.getInterfaceArtInfo("INTERFACE_BUTTONS_LEFT").getPath(), 25, self.H_SCREEN - 35, 28, 28, WidgetTypes.WIDGET_GENERAL, -1, -1 )
		screen.setImageButton("DiplomacyMission_NextPage", ArtFileMgr.getInterfaceArtInfo("INTERFACE_BUTTONS_RIGHT").getPath(), 55, self.H_SCREEN - 35, 28, 28, WidgetTypes.WIDGET_GENERAL, -1, -1 )

		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_DEFAULT_SETTINGS", "Global Rules")
		screen.setButtonGFC("DiplomacyMissionDefaultsPage", text, "", 30, 8, 150, 35, WidgetTypes.WIDGET_GENERAL, -1, -1, ButtonStyles.BUTTON_STYLE_STANDARD)

		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_CUSTOM_SETTINGS", "Custom Rules")
		screen.setButtonGFC("DiplomacyMissionCustomPage", text, "", 178, 8, 150, 35, WidgetTypes.WIDGET_GENERAL, -1, -1, ButtonStyles.BUTTON_STYLE_STANDARD)

		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_DIPLOMATIC_SETTINGS", "All Nations")
		screen.setButtonGFC("DiplomacyMissionDiplomaticPage", text, "", 326, 8, 150, 35, WidgetTypes.WIDGET_GENERAL, -1, -1, ButtonStyles.BUTTON_STYLE_STANDARD)

		self.drawDefaultSettingsPage(True)

		global currentPage
		currentPage = 0

		return 0

	def updateCivilizationsList(self, bShow):
		global currentPage

		screen = self.getScreen()
		self.W_SCREEN = self.getScreenWidth()

		civs = self.getCivilizations(self.sortingMethod)
		
		#clear existing dropdown handlers
		self.dropdownHandlers = []

		if bShow:
			#Enable Next page and prev page buttons
			screen.show ("DiplomacyMission_PrevPage")
			screen.show ("DiplomacyMission_NextPage")
			screen.enable("DiplomacyMission_PrevPage", currentPage > 0)
			screen.enable("DiplomacyMission_NextPage", (math.floor(len(civs) / self.CIVS_PER_PAGE) - currentPage > 0))

			#Sorting dropdown
			text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_SORT_ORDER", "Sorting Order: ")
			screen.setText("DiplomacyMission_EmbassySortingLabel", "DiplomacyMissionBG", text, CvUtil.FONT_LEFT_JUSTIFY, 100, self.H_SCREEN - 33, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
			screen.addDropDownBoxGFC("DiplomacyMission_EmbassySortingList", 200, self.H_SCREEN - 38, 150, WidgetTypes.WIDGET_GENERAL, -1, -1, FontTypes.GAME_FONT)
			screen.addPullDownString("DiplomacyMission_EmbassySortingList", "By Score", 0, 0, True)
			screen.addPullDownString("DiplomacyMission_EmbassySortingList", "By Power", 1, 1, False)
			screen.addPullDownString("DiplomacyMission_EmbassySortingList", "By Attitude", 2, 2, False)
		else:
			screen.hide ("DiplomacyMission_PrevPage")
			screen.hide ("DiplomacyMission_NextPage")
			screen.hide("DiplomacyMission_EmbassySortingLabel")
			screen.hide("DiplomacyMission_EmbassySortingList")

		bSecondColumn = False
		iy = 55
		
		for i, player in enumerate(civs):
			szWidget = CvUtil.convertToStr("DiplomacyMission_" + gc.getPlayer(player).getName())
			if (bShow and i >= currentPage * self.CIVS_PER_PAGE and i < (currentPage + 1) * self.CIVS_PER_PAGE):

				# reset y position for 2nd panel
				if iy > self.H_SCREEN - 140:
					iy = 55
					bSecondColumn = True

				xStart = 20
				xEnd = self.W_SCREEN / 2 + 30
				panel = "DiplomacyMissionLeftPanel"
				if (bSecondColumn):
					panel = "DiplomacyMissionRightPanel"
					xEnd = self.W_SCREEN + 10
					xStart = self.W_SCREEN / 2 + 20

				szAttitudeHelp = AttitudeUtil.getAttitudeString(player, gc.getGame().getActivePlayer())

				screen.setText(szWidget + "_Text", panel, u"<font=4>" + gc.getPlayer(player).getCivilizationDescription(0) + u"</font>", CvUtil.FONT_LEFT_JUSTIFY, xStart, iy, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_CONTACT_CIV, player, -1)
				if not szAttitudeHelp is None:
					szAttitudeText = "( " + AttitudeUtil.getAttitudeText(player, gc.getGame().getActivePlayer(), True, True, False, False) + " )"
					screen.setHelpLabel(szWidget + "_TextAttitude", panel, szAttitudeText, CvUtil.FONT_LEFT_JUSTIFY, xStart + 2, iy + 30, 0.1, FontTypes.SMALL_FONT, szAttitudeHelp)

				#embassy dropdown
				text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_EMBASSY_LIST", "Embassy Requests: ")
				screen.setLabel(szWidget + "_EmbassyLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
				self.createDropdownWidget(szWidget, "_DropDown_Embassy", "Ask", xEnd - 190, iy, 150, player, DiplomacyRequestType.EMBASSY_REQUEST)
				iy += 30
				
				#open borders dropdown
				text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_OPEN_BORDERS_LIST", "Open Borders Requests: ")
				screen.setLabel(szWidget + "_OpenBordersLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
				self.createDropdownWidget(szWidget, "_DropDown_OpenBorders", "Ask", xEnd - 190, iy, 150, player, DiplomacyRequestType.OPEN_BORDERS_REQUEST)
				iy += 30
				
				#tribute dropdown
				text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_TRIBUTE_LIST", "Tribute Demands: ")
				screen.setLabel(szWidget + "_TributeLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
				self.createDropdownWidget(szWidget, "_DropDown_Tribute", "Ask", xEnd - 190, iy, 150, player, DiplomacyRequestType.TRIBUTE_REQUEST)
				iy += 30
				
				#unit trading dropdown
				text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_UNIT_TRADING", "Unit Trading: ")
				screen.setLabel(szWidget + "_UnitTradingLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
				self.createDropdownWidget(szWidget, "_DropDown_UnitTrading", "Ask", xEnd - 190, iy, 150, player, DiplomacyRequestType.UNIT_TRADING_REQUEST)
				iy += 30

				iy += 15
			else:
				screen.hide(szWidget + "_Text")
				screen.hide(szWidget + "_TextAttitude")
				screen.hide(szWidget + "_EmbassyLabel")
				screen.hide(szWidget + "_DropDown_Embassy")
				screen.hide(szWidget + "_OpenBordersLabel")
				screen.hide(szWidget + "_DropDown_OpenBorders")
				screen.hide(szWidget + "_TributeLabel")
				screen.hide(szWidget + "_DropDown_Tribute")
				screen.hide(szWidget + "_UnitTradingLabel")
				screen.hide(szWidget + "_DropDown_UnitTrading")

	def createDropdownWidget(self, szWidgetName, szWidgetSuffix, szDefaultValue, x, y, width, ePlayer = -1, eRequestType = DiplomacyRequestType.NO_REQUEST):
		screen = self.getScreen()
		
		szFullWidgetName = szWidgetName + szWidgetSuffix
		BugUtil.debug("creating dropdown widget: %s (%s)", szWidgetName + szWidgetSuffix, szFullWidgetName)

		screen.addDropDownBoxGFC(szWidgetName + szWidgetSuffix, x, y, width, WidgetTypes.WIDGET_GENERAL, -1, -1, FontTypes.GAME_FONT)
		
		eValue = DiplomacyRequestAction.DEFAULT_ACTION
		if (ePlayer != -1 and eRequestType != DiplomacyRequestType.NO_REQUEST):
			eValue = gc.getPlayer(gc.getGame().getActivePlayer()).getRequestAction(ePlayer, eRequestType)
		
		#setting values
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_DEFAULT_ITEM", "Default") + " (" + szDefaultValue + ")"
		screen.addPullDownString(szFullWidgetName, text, 0, 0, eValue == DiplomacyRequestAction.DEFAULT_ACTION)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_ALWAYS_ASK", "Always Ask")
		screen.addPullDownString(szFullWidgetName, text, 1, 1, eValue == DiplomacyRequestAction.ALWAYS_ASK)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_ALWAYS_REJECT", "Always Reject")
		screen.addPullDownString(szFullWidgetName, text, 2, 2, eValue == DiplomacyRequestAction.ALWAYS_REJECT)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_ALWAYS_ACCEPT", "Always Accept")
		screen.addPullDownString(szFullWidgetName, text, 3, 3, eValue == DiplomacyRequestAction.ALWAYS_ACCEPT)
		if (ePlayer != -1 and eRequestType != DiplomacyRequestType.NO_REQUEST):
			def handler(szWidget, inputClass):
				szFullWidget = szWidgetName + szWidgetSuffix + "0"
				BugUtil.debug("szWidget: %s, szFullWidget: %s", szWidget, szFullWidget)
				if (szWidget == szFullWidget):
					gc.getPlayer(gc.getGame().getActivePlayer()).setRequestAction(ePlayer, eRequestType, inputClass.getData())
			
			self.dropdownHandlers.append(handler)

	def getCivilizations(self, sortMethod):

		def powerCompare(iPlayer1, iPlayer2):
			return gc.getPlayer(iPlayer2).getPower() - gc.getPlayer(iPlayer1).getPower()

		def attitudeCompare(iPlayer1, iPlayer2):
			att1 = AttitudeUtil.getAttitudeCount(iPlayer2, gc.getGame().getActivePlayer())
			att2= AttitudeUtil.getAttitudeCount(iPlayer1, gc.getGame().getActivePlayer())
			if not (att1 is None or att2 is None):
				return att1 - att2
			return 100

		def scoreCompare(iPlayer1, iPlayer2):
			return gc.getGame().getPlayerScore(iPlayer2) - gc.getGame().getPlayerScore(iPlayer1)

		civs = []
		for j in range(gc.getMAX_CIV_PLAYERS()):
			if not j == gc.getGame().getActivePlayer() and gc.getPlayer(j).isAlive():
				if True or gc.getTeam(gc.getGame().getActiveTeam()).isHasMet(gc.getPlayer(j).getTeam()):
					civs.append(j)
		if (sortMethod == "Power"):
			return sorted(civs, cmp=powerCompare)
		elif (sortMethod == "Attitude"):
			return sorted(civs, cmp=attitudeCompare)
		elif (sortMethod == "Score"):
			return sorted(civs, cmp=scoreCompare)
		else:
			return civs

	def handleInput (self, inputClass):
		""" Handles the input for this screen..."""
		screen = self.getScreen()
		code = inputClass.getNotifyCode()
		BugUtil.debugInput(inputClass)

		global currentPage

		szWidget = inputClass.getFunctionName() + str(inputClass.getID())
		if ( code == NotifyCode.NOTIFY_LISTBOX_ITEM_SELECTED ):
			if (szWidget == "DiplomacyMission_EmbassySortingList0"):
				if (inputClass.getData() == 0):
					self.sortingMethod = "Score"
				elif (inputClass.getData() == 1):
					self.sortingMethod = "Power"
				elif (inputClass.getData() == 2):
					self.sortingMethod = "Attitude"

				self.updateCivilizationsList(True)
			else:
				BugUtil.debugInput(inputClass)
				for dropdownHandler in self.dropdownHandlers:
					dropdownHandler(szWidget, inputClass)

		if inputClass.getNotifyCode() == NotifyCode.NOTIFY_CLICKED:
			if (szWidget == "DiplomacyMission_NextPage0"):
				currentPage += 1
				self.updateCivilizationsList(True)
			if (szWidget == "DiplomacyMission_PrevPage0"):
				currentPage -= 1
				self.updateCivilizationsList(True)
			if (szWidget == "DiplomacyMissionDefaultsPage0"):
				self.updateCivilizationsList(False)
				self.drawDefaultSettingsPage(True)
				self.drawCustomRulesPage(False)
			if (szWidget == "DiplomacyMissionDiplomaticPage0"):
				self.updateCivilizationsList(True)
				self.drawDefaultSettingsPage(False)
				self.drawCustomRulesPage(False)
			if (szWidget == "DiplomacyMissionCustomPage0"):
				self.updateCivilizationsList(False)
				self.drawDefaultSettingsPage(False)
				self.drawCustomRulesPage(True)
		return 0

	def drawCustomRulesPage(self, bShow):
		screen = self.getScreen()
		
		if not bShow:
			screen.hide(szWidget + "_Settings")
			screen.hide(szWidget + "_Conditions")
			screen.hide(szWidget + "_CustomRules")
			return

		szWidget = "DiplomacyMission_CustomRulesPage"
		xStart = 20
		xEnd = self.W_SCREEN / 2 + 30
		panel = "DiplomacyMissionLeftPanel"
		self.W_SCREEN = self.getScreenWidth()
		iy = 55

		#create custom rules
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_CUSTOM_SETTINGS", "Create Custom Rules:")
		screen.setLabel(szWidget + "_Settings", panel, u"<font=4>" + text + u"</font>", CvUtil.FONT_LEFT_JUSTIFY, xStart, iy, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
		iy += 20
		
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_CONDITIONS", "Conditions:").upper()
		screen.setLabel(szWidget + "_Conditions", panel, u"<font=3b>" + text + u"</font>", CvUtil.FONT_LEFT_JUSTIFY, xStart, iy, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
		iy += 20
		
		screen.addDropDownBoxGFC(szWidget + "_ConditionDropdown", xEnd - 190, iy, 150, WidgetTypes.WIDGET_GENERAL, -1, -1, FontTypes.GAME_FONT)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_DEFAULT_ITEM", "Attitude")
		screen.addPullDownString(szWidget + "_ConditionDropdown", text, 0, 0, True)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_ALWAYS_ASK", "Score")
		screen.addPullDownString(szWidget + "_ConditionDropdown", text, 1, 1, False)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_ALWAYS_REJECT", "Power")
		screen.addPullDownString(szWidget + "_ConditionDropdown", text, 2, 2, False)
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_ALWAYS_ACCEPT", "Religion")
		screen.addPullDownString(szWidget + "_ConditionDropdown", text, 3, 3, False)

		#list custom rules
		panel = "DiplomacyMissionRightPanel"
		xEnd = self.W_SCREEN + 10
		xStart = self.W_SCREEN / 2 + 20
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_CUSTOM_SETTINGS", "Custom Rules:")
		screen.setLabel(szWidget + "_CustomRules", panel, u"<font=4>" + text + u"</font>", CvUtil.FONT_LEFT_JUSTIFY, xStart, iy, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)

	def drawDefaultSettingsPage(self, bShow):
		screen = self.getScreen()

		szWidget = "DiplomacyMission_DefaultPage"
		xStart = 20
		xEnd = self.W_SCREEN / 2 + 30
		panel = "DiplomacyMissionLeftPanel"
		self.W_SCREEN = self.getScreenWidth()
		iy = 55

		if not bShow:
			screen.hide(szWidget + "_Settings")
			screen.hide(szWidget + "_DefaultEmbassyLabel")
			screen.hide(szWidget + "_DefaultDropdown_Embassy")
			screen.hide(szWidget + "_DefaultOpenBordersLabel")
			screen.hide(szWidget + "_DefaultDropDown_OpenBorders")
			screen.hide(szWidget + "_DefaultTributeLabel")
			screen.hide(szWidget + "_DefaultDropdown_Tribute")
			screen.hide(szWidget + "_DefaultUnitTradingLabel")
			screen.hide(szWidget + "_DefaultDropDown_UnitTrading")
			return 0

		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_DEFAULT_SETTINGS", "Default Settings:")
		screen.setLabel(szWidget + "_Settings", panel, u"<font=4>" + text+ u"</font>", CvUtil.FONT_LEFT_JUSTIFY, 20, iy, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)

		#dropdown
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_EMBASSY_LIST", "Embassy Requests: ")
		screen.setLabel(szWidget + "_DefaultEmbassyLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
		self.createDropdownWidget(szWidget, "_DefaultDropdown_Embassy", "Ask", xEnd - 190, iy, 150)
		iy += 30

		#dropdown
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_OPEN_BORDERS_LIST", "Open Borders Requests: ")
		screen.setLabel(szWidget + "_DefaultOpenBordersLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
		self.createDropdownWidget(szWidget, "_DefaultDropDown_OpenBorders", "Ask", xEnd - 190, iy, 150)
		iy += 30

		#dropdown
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_TRIBUTE_LIST", "Tribute Demands: ")
		screen.setLabel(szWidget + "_DefaultTributeLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
		self.createDropdownWidget(szWidget, "_DefaultDropdown_Tribute", "Ask", xEnd - 190, iy, 150)
		iy += 30

		#unit tading dropdown
		text = BugUtil.getPlainText("TXT_KEY_DIPLOMACY_MISSION_UNIT_TRADING", "Unit Trading: ")
		screen.setLabel(szWidget + "_DefaultUnitTradingLabel", panel, text, CvUtil.FONT_RIGHT_JUSTIFY, xEnd - 195, iy + 6, 0.1, FontTypes.SMALL_FONT, WidgetTypes.WIDGET_GENERAL, -1, -1)
		self.createDropdownWidget(szWidget, "_DefaultDropDown_UnitTrading", "Ask", xEnd - 190, iy, 150)
		iy += 30
