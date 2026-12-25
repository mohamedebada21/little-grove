# Little Grove • بستاني

**[Download Little Grove 2.4 for Android](https://raw.githubusercontent.com/mohamedebada21/little-grove/main/LittleGrove-2.4.apk)** · [دليل التثبيت بالعربية](AR.md) · [Verify your download](SHA256SUMS)

Twelve short learning games in English and Arabic. Play offline on an **Android 11 or newer** phone or tablet in landscape. No account, ads, purchases or computer required for the games. **[Quran practice](#quran-practice)** needs a separate one-time Mac download. This APK is distributed directly by Mohamed Ebada outside Google Play. It won't run on an iPhone or iPad.

![Little Grove illustrated home screen with letters, numbers, counting, colors, shapes and tracing](previews/LittleGrove.png)

## Install on the child's device

An adult should handle installation. Leave Google Play Protect on.

1. On the Android device, open this page in Chrome and tap **[Download Little Grove 2.4](https://raw.githubusercontent.com/mohamedebada21/little-grove/main/LittleGrove-2.4.apk)**. The file is **LittleGrove-2.4.apk** (57,838 bytes). You don't need a GitHub account or the repository ZIP.
2. Open **Downloads** in your browser or Files app and tap the APK. If Android asks for permission, confirm the file came from this repository. Open **Settings** from the prompt and allow installation for that browser or file manager only. Return to the installer.
3. Tap **Install**, then **Open**. After installation, search Settings for **Install unknown apps**, select the same browser or file manager and turn **Allow from this source** off.
4. If Play Protect flags the file, or a family, school or device policy blocks it, stop. Keep the protection enabled. See [Google's installation guidance](https://support.google.com/android/answer/9457058).

## First five minutes

- Tap **Sunny** to switch players. An adult can rename Sunny and Sprout in **Parents**. Each child has separate stars, language, sound and level settings.
- Start in **Basics → Counting**. Count each apple aloud as you tap it. Level 1 uses two choices and counts to five. Level 2 adds a third choice and counts to ten.
- Tap **العربية** for Arabic or **English** to switch back. **Hear** repeats a question. If speech is missing, install an [offline voice](https://support.google.com/accessibility/android/answer/6006983) for the selected language in Android's text-to-speech settings and reopen the game. Animal sounds are spoken imitations.
- In **Explore**, try repeating patterns, addition, subtraction, animals, initial letters or daily Islamic phrases. **Daily duas → Read together** opens the Quran reader. Tap **Duas** for two supplications.
- In **Parents**, authenticate with the device's PIN, pattern or password, choose a daily play limit and tap **Save**. The limit starts off, covers both players and resets at midnight. It only covers active games. For device-level restrictions, see [Android app pinning](https://support.google.com/android/answer/9455138).

![Explore menu showing the other six activities](previews/Explore.png)

## Quran practice

**Optional for families with a Mac.** An adult sets this up once. The APK alone contains the games. The Mac downloads the Arabic text and Sheikh Mahmoud Khalil Al-Husary’s recitation for **114 surahs and 6,236 verses**. Allow about 3 GB free on each device. Keep the Mac online and awake during setup.

1. Install or update the public APK above and open it once. On your Mac, install [Python 3.9 or newer](https://www.python.org/downloads/macos/) and [Android Platform Tools for Mac](https://developer.android.com/tools/releases/platform-tools). Extract the tools so that `~/Downloads/platform-tools/adb` exists. The Android Studio SDK or adb on PATH also works.
2. [Download the Mac setup ZIP](https://raw.githubusercontent.com/mohamedebada21/little-grove/main/LittleGrove-Quran-Mac-2.4.zip) and extract it. Review [QuranSetup.py](QuranSetup.py) and [checksums](SHA256SUMS). Connect one unlocked Android device by data cable. Enable [USB debugging](https://developer.android.com/studio/debug/dev-options) and authorize only your own trusted Mac.
3. In Terminal type `python3` followed by a space, drag the extracted **QuranSetup.py** into the window and press Return. Wait for **Ready**. Close the reader, disconnect USB and turn off USB debugging. No running computer is needed for practice.
4. Open **Explore → Daily duas → Read together → Surahs**. Choose a chapter, tap **Verse** to jump and **Listen** to start. Green means listen. Gold invites your child to repeat aloud. Tap **Auto pause** to switch to **Wait for me**, then **I’m ready** to continue. **Rounds** cycles from one to three. Each surah remembers the last verse viewed on this device. Scroll for long verses. No voice recording or grading.

If audio is missing, raise media volume and rerun setup with the same device. The Mac caches the files in `~/Library/Application Support/LittleGroveQuran24`. The script checks verse counts and USB copies. The full download and playback have not been tested on a physical tablet. [Arabic text from Quran JSON 3.1.2](https://github.com/risan/quran-json) by Risan Bagja Pradana, grouped by chapter under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). [Audio from EveryAyah](https://everyayah.com/data/Husary_128kbps/).

## Voice and startup

In **Parents → Main voice**, preview the installed offline voices for the current game language. Quran practice uses separate recordings. **Choose Home app for startup** lets an adult set Little Grove as the Android Home app after unlock. Select the previous launcher to undo this. It does not lock the device.

## Updates, privacy and help

Use this page for updates. Open the newer APK over the existing public app and choose **Update**. The public edition installs separately from the original personal test build and does not import its progress. Avoid uninstalling or clearing storage unless you want to erase the local profiles.

The app has no internet permission or analytics SDK. It saves names, stars, progress and time on the device. Android handles authentication. The app requests the system authentication permission and uses the installed speech engine. It does not request a camera, microphone, location or contacts. Any player with device access can switch profiles.

**App not installed?** Check Android version, storage, download completeness and device management restrictions. If it persists, [report a problem](https://github.com/mohamedebada21/little-grove/issues) with the model, Android version and error text. Leave out children's names, personal screenshots and PINs. Issues are public.

**Build details** · Native Java and Android Canvas · `com.mohamedebada.littlegrove` · Version 2.4 (7) · [SHA-256](SHA256SUMS). The game passed 9,600 simulated question flows and 37,416 practice sequences. Images are rendered previews. Physical device compatibility, speech and authentication vary by device.

This repository distributes the signed Android app and guides. The Mac helper is included. Android signing keys and app source stay private.
