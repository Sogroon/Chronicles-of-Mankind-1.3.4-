# Chronicles of Mankind (CoM)

A total conversion mod for **Sid Meier's Civilization IV: Beyond the Sword**, with an extensive custom C++ game core (DLL), Python scripting, and XML data.

This repository contains the **source code and data files only**: C++ (`.cpp`, `.h`), XML, and Python. Art and sound files are not stored here (see [Downloads](#downloads)).

## Repository contents

| Folder | Contents |
|---|---|
| `CvGameCoreDLL/` | C++ source of the game core (DLL) and its Visual Studio project files |
| `Assets/` | XML data and Python scripts (art and sound excluded) |

The build toolchain and libraries (the `deps/` folder: compiler toolkit, platform SDK, Boost, Python) are **not** included, because they are third-party files with their own terms.

## Downloads

The playable mod (including art and sound) and the compiled `CvGameCoreDLL.dll` are published under **Releases**. Large art and sound packages are split into several zip files, each under 2 GB. Each zip keeps the mod's folder structure (`Assets/...`), and every file appears in only one zip. Unzip them all into the same mod folder.

[Add a link to the Releases page here, and to the forum thread if you like.]

## Building the DLL

1. Open `CvGameCoreDLL/project/CvGameCoreDLL.sln` in Visual Studio.
2. Provide the toolchain and libraries that the project expects under `CvGameCoreDLL/deps/` (not included in this repository).
3. Build the **Release** configuration and copy the resulting `CvGameCoreDLL.dll` into the mod's `Assets` folder.

[Edit these steps to match your real setup, including the Visual Studio version.]

## Credits

Chronicles of Mankind is built on the work of others. Thank you to:

- **Firaxis Games / 2K**, for Civilization IV: Beyond the Sword and its SDK.
- **BetterBTS**, **A New Dawn**, and **RevDCM**, whose source code this mod's game core is derived from. [Add the authors' names exactly as given in each project's own readme or credits file.]
- **RapidXML** by its author(s), included under `rapidxml/` with its own license in `rapidxml/license.txt`.
- **bssth** and **LightLiar**, for the OpenCiv4 port of the game core. [Keep this line only if they agree to be named here.]
- [Add any other mod components, modders, and testers.]

## Permissions and licensing

**The status of this repository's license is still being worked out.** Until it is settled, please treat the following as the rules:

- The source is shared so that it can be **read, built, and ported** (for example, to OpenCiv4).
- [Choose and edit what you allow: modified versions, redistribution, using parts in other mods, commercial use, and so on.]
- If you want to reuse code outside these purposes, ask first: [forum thread or contact link].
- Code that comes from Firaxis, BetterBTS, A New Dawn, RevDCM, RapidXML, or any other third party **keeps its original license and copyright notices**. Nothing here changes those terms.
- This mod is provided "as is", without warranty of any kind.

Chronicles of Mankind is an unofficial fan modification and is not affiliated with or endorsed by Firaxis Games, 2K, or Take-Two Interactive.

## Contact

Forum: [link to your CivFanatics thread]. Name: Nexus.
