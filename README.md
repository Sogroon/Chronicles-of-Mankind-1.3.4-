# Chronicles of Mankind (CoM)

A total conversion mod for **Sid Meier's Civilization IV: Beyond the Sword**, with an extensive custom C++ game core (DLL), Python scripting, and XML data.

This repository contains the **source code and data files only**: C++ (`.cpp`, `.h`), XML, and Python.

## Repository contents

| Folder | Contents |
|---|---|
| `CvGameCoreDLL/` | C++ source of the game core (DLL) and its Visual Studio project files |
| `Assets/` | XML data and Python scripts |

The build toolchain and libraries (the `deps/` folder: compiler toolkit, platform SDK, Boost, Python) are **not** included, because they are third-party files with their own terms.

## Downloads

The compiled `CvGameCoreDLL.dll` and the downloadable mod packages are published under **Releases**.

[Add a link to the Releases page here, and to the forum thread if you like.]

## Building the DLL

1. Open `CvGameCoreDLL/project/CvGameCoreDLL.sln` in Visual Studio.
2. Provide the toolchain and libraries that the project expects under `CvGameCoreDLL/deps/` (not included in this repository).
3. Build the **Release** configuration and copy the resulting `CvGameCoreDLL.dll` into the mod's `Assets` folder.

[Edit these steps to match your real setup, including the Visual Studio version.]

## Credits

Chronicles of Mankind is built on the work of others. Thank you to:

- **Firaxis Games / 2K**, for Civilization IV: Beyond the Sword and its SDK.
- **BetterBTS**, **A New Dawn**, and **RevDCM**, whose source code this mod's game core is derived from. [Zappara, Afforess, 45°, Vokarya, dbkblk]
- **F1rpo** , **Keldath** and others for their practical help and advices
- **RapidXML** by its author(s), included under `rapidxml/` with its own license in `rapidxml/license.txt`.
- **Python** (Python Software Foundation), whose standard library is included under `Assets/openciv4-demo-com-nexus-39f5e31/python/` with its own license in `LICENSE.txt` there.
- **bssth** and **LightLiar**, for the OpenCiv4 port of the game core.
- **ZaZpany** for the Bonasus port of the game core.



## Permissions and licensing

These permissions cover **only the original code and data files created by Nexus for Chronicles of Mankind**. Code and files that come from Firaxis, BetterBTS, A New Dawn, RevDCM, RapidXML, Python or any other third party **keep their own licenses and copyright notices**, and nothing here changes those terms.

Nexus grants the following permissions for CoM's own contributions:

1. **Reading, building and porting.** Anyone may read and build this source and port it to other platforms, including OpenCiv4.
2. **Use by other modders.** Any modder may use CoM's own code and data files in their own work, including modified versions. Giving credits to the original modders (including Nexus) is a kind and respectful thing. So, try not to forget it ;) 
3. **Distribution** The mod may be offered for one-click installation, for example on openciv4.org, on these conditions: credit to Nexus is kept, players need their own legitimate copy of Civilization IV: Beyond the Sword, and no Firaxis game files are redistributed.

Any source published for a port must keep the credits and license notices listed in this README.

This mod is provided "as is", without warranty of any kind.

Chronicles of Mankind is an unofficial fan modification and is not affiliated with or endorsed by Firaxis Games, 2K, or Take-Two Interactive.

## Contact

Forum: [link to your CivFanatics thread]. Name: Nexus.
