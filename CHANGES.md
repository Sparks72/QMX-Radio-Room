# Radio Room for QMX (formerly QRM Fusion Tabbed) – changes

**▶ Live demo: [sparks72.github.io/QMX-Radio-Room](https://sparks72.github.io/QMX-Radio-Room/)**: runs in Chrome or Edge, nothing to install. Connect your QMX by USB for full control.

Changes from `QRM_Fusion_Tabbed1.html` to `QRM_Fusion_Tabbed2.html`.


## Quieter spectrum and waterfall, focus back to the logger (12 Dec 2026)

- **New: Smoothing (Low / Med / High)** under the spectrum on the Radio tab. It averages the noise over time, so the spectrum line and the waterfall are calmer and weak signals stand out from a darker background. Med is the new default; Low is the old, livelier look. The choice is remembered.
- **New: Focus back to logger.** Clicking a station in the spectrum or waterfall brings the browser to the front, so N1MM Logger+ (or any other program) loses the keyboard. With this ticked, and the small helper `tools/RadioRoom-FocusBack.ahk` running on the PC (needs the free AutoHotkey v2), the program you were using gets the keyboard back straight after the click. A web page cannot switch Windows programs by itself, which is why the helper is needed. Off by default.

## RADE V1 digital voice (11 Dec 2026, 2)

- **New: 📡 RADE tab.** FreeDV's RADE V1 digital voice, transmit and receive, inside Radio Room. It is the RADE V1 Transceiver (sparks72.github.io/rade-tx) with everything it has: Transmit / End over (Space), Esc to unkey, the safety limit, decoding with SNR and offset, Hear the rig, the waterfall, FreeDV band buttons, scan, and saving or decoding recordings.
- **It uses Radio Room's connection to the QMX.** There is no second Connect: keying, tuning, the sideband (LSB below 10 MHz, USB above), RF gain and volume all go through Radio Room, and RADE follows the rig's replies too. Connect the radio on the Radio tab first.
- **Still one file.** RADE, engine and all, is inside index.html (now about 14.6 MB), so Radio Room works the same from GitHub Pages or from a copy on disk. The RADE engines only start the first time the RADE tab is opened.
- **Esc anywhere in Radio Room** ends a RADE over and unkeys at once.
- **RADE will not transmit until To rig is chosen.** With no device chosen the browser would send RADE to the speakers at full level and the rig would get nothing; now it says to choose the devices instead. Inside Radio Room the RADE tab looks for the audio devices by itself when it opens.
- **Radio Room's speakers are muted while RADE transmits** (as for Radio Room's own transmit), so you don't hear the band and your own signal at full volume during an over.
- If Radio Room's own audio is running while RADE is in use, a **Stop Radio Room's audio** button appears, so the band is not heard twice (RADE has its own "Hear the rig").
- **Licences** for the RADE parts (rade_c, Opus, FARGAN; BSD) are shown in the RADE tab. tools/embed_rade.py puts a new rade-tx release into index.html.

## CW Filter keys on the Radio tab (11 Dec 2026)

- **New: CW Filter panel**, under Autotune on the Radio tab. It has a DSP FILTER ON/OFF key and one key for each bandwidth (300, 250, 200, 150, 100, 75 and 50 Hz), so there is no need to go to Audio & DSP to change the width.
- Picking a width in CW also switches the filter on. The lit key shows the width in use. Outside CW the keys are greyed out.
- It works the same filter as Audio & DSP → CW DSP Filter, so both places always agree. It can be moved like the other panels, and hidden under Settings → Panel Visibility.
- The CONNECTED / DISCONNECTED line and the clock have moved from the VFO & Transmit panel to the Connection panel, so they stay with the Connect button wherever the panels are placed.
- **One panel per top-row box:** the top row of the Radio tab has a fixed height, so a second panel dropped into one of its boxes was cut off. Such a panel now moves by itself to the lower box with the most free room (usually under Autotune). Layouts saved that way are tidied up when the page opens.
- **Mode changed on the radio itself** (with its own buttons) now switches the CW DSP filter off and on just as the Mode keys do. Before, the filter could stay on in SSB.

## LED noise filter in I/Q mode (10 Dec 2026, 3)

- **New: LED noise filter**, under the waterfall on the Radio tab (I/Q mode only, off at first). It is meant for noise that shows as a row of equally spaced lines across the band, as from LED lamps, dimmers and switch-mode supplies.
- It finds the spacing by itself in about 3 seconds, follows it when it drifts, and removes each line with its own narrow filter (about 16 Hz wide). What lies between the lines is left alone. The readout shows the spacing and the number of lines.
- A signal sitting exactly on one of the lines is weakened too. A line far stronger than its neighbours is taken for a station and left alone.
- The noise blanker cannot do this job: the pulses come too close together to cut out, and it pauses. Both can be on together.

## Noise blanker in I/Q mode (10 Dec 2026, 2)

- **New: Noise blanker** (Off / Low / Normal / High), under the waterfall on the Radio tab. It is meant for short, strong pulses such as electric fences, ignition, thermostats and static, and works in I/Q mode only.
- It works on the whole 48 kHz band before the receive filter and the AGC, so a pulse is cut out while it is still short, and no longer pushes the volume down afterwards. The waterfall gets cleaner too.
- Strong stations are predicted and subtracted first, so they neither set it off nor hide weaker pulses. The gap is filled with the predicted signal instead of silence.
- The small readout shows how many pulses per second are being removed. If the noise is not made of short pulses, the blanker pauses itself and says so.

## TUNE gives a carrier (10 Dec 2026)

- **TUNE switched the radio to transmit but sent no signal.** It used `TX;`, which in CW only puts the QMX into transmit. It now keys down with `KD1;`, so there is a steady carrier for your tuner or an SWR check.
- **The carrier always comes off:** after 10 seconds, on a second click, with Esc, with the RX button, when you disconnect, and when the page is closed. During TUNE the radio's own CAT timeout is also switched on as a backup.

## S-meter reads correctly (9 Dec 2026, 5)

- **The S-meter read far too low:** a signal that filled the QMX's own S-meter showed only about S5. The radio reports its S-meter in dB above S0 (6 dB per S-unit, S9 = 54 dB), but the app treated the number as part of a 0 to 255 scale. Both meters and the Quick Controls reading now use the radio's own scale: 24 dB reads S4, 54 dB reads S9, 74 dB reads S9+20.
- The S-meter on the Audio & DSP tab now has the same printed scale as the Radio tab, up to S9+60. Before, it ended at S9.
- The reading is as accurate as the radio's: in the QMX, the S-meter level depends on the RF gain set for each band in the Band Configuration.

## 160 m stays for good (9 Dec 2026, 4)

- **160 m could still disappear after connecting a QMX+**, when the radio's answer for the first band slot got lost on the USB line. The band buttons are now generous: a QMX+ (160 m or 6 m found, or 7 or more bands) always gets all its bands; if any slot does not answer clearly on a plain QMX, no band is hidden; and every band found once, or seen on the radio, is remembered for next time.
- The CAT log now lists the answer of every band slot ("Band table: 0:160 1:80 …"), which helps if a band button is ever missing again.

## Band edge stop (9 Dec 2026, 3)

- **No more jump to 160 m when tuning past a band edge:** the QMX switches to its first band (160 m on the QMX+) when it gets a CAT frequency outside its band table. The Radio Room's dial (mouse, wheel and keys) now stops at the band edge and shows "⚠ Band edge" in the frequency display. If the radio was tuned outside the band with its own dial, the first turn of the Radio Room dial brings it back to the nearest edge of that band. The radio's own dial can still go past the edge.

## Day and night display (9 Dec 2026, 2)

- **Day (light)** display: the front panel turns light for daylight or a bright room. The spectrum, waterfall, meter, knobs and frequency display keep their real look.
- **Night (dark)** display: simply dimmer and calmer, with no colour tint. Red and amber are still there for dark-adapted eyes.
- The 🌗 button in the tab bar steps **Day → Normal → Night → Day**; Night uses the style chosen under Settings → Day / Night Display → *At night use* (Dark, Red or Amber).
- *Night automatically* now also has *By day use* (Normal or Day), so the display can switch between a light day and a dark night on its own.

## Zoom, dual receive, split, Tune and fit to window (9 Dec 2026)

- **160 m stays after connecting a QMX+:** the band buttons are read from the radio's band table. A stray "?" reply from the last status poll could be taken as the answer for the first slot (160 m on the QMX+), and the real answer was then lost, so 160 m disappeared. The app now waits for the line to go quiet, asks again when the answer is "?", keeps late answers, and shows a band button again whenever the radio is actually on that band.
- **Fit to window (⤢ Fit, in the tab bar, on by default):** the whole front panel is scaled to the browser window, so there is nothing to scroll. Click it to go back to the fixed size. Phones keep their one-column layout.
- **TUNE button (VFO & Transmit panel):** a steady carrier for the tuner or an SWR check. It switches to CW, keys the transmitter over CAT, and drops back to receive (and to the previous mode) after 10 seconds, when you click it again, or with Esc.
- **SPLIT button:** receive on VFO A, transmit on VFO B (FR0 + FT1). VFO B shows as a magenta marker with "TX" in the spectrum.
- **DUAL RX (I/Q mode):** a second PC receiver plays the other VFO at the same time: VFO A in the left ear and VFO B in the right (or both mixed, or B only), with its own volume, under the waterfall. The other VFO has to be inside the 48 kHz I/Q window (from about 36 kHz below to 12 kHz above the dial).
- **Shift-click or right-click in the spectrum or waterfall** puts the other VFO there, e.g. on the station the DX just worked, so you call where he is listening.
- **Zoom (I/Q view):** − / + next to the spectrum source, or the mouse wheel over the spectrum or waterfall, from ×1 (48 kHz) to ×32 (1.5 kHz) around the dial. Zoomed in, the view uses a finer 8192-point FFT (about 6 Hz per bin, Blackman-Harris window), so a CW signal shows as a clear, wide peak and you can see whether you are zero beat or a little off.
- The VFO B button had two click handlers, so every press sent its commands twice; now once.

## Waterfall fix (8 Dec 2026)

- **I/Q view no longer goes black at one side while tuning:** when you tuned, the QMX moved its 48 kHz I/Q window with the dial, but the view kept its old scale until the dial came near an edge. Part of the spectrum and waterfall then showed no data and stayed black, and the black strip grew the further you tuned (reported on 80 m, tuning down towards 3500 kHz). The view now follows the I/Q window as soon as it moves, so the band always fills the width, and the waterfall history shifts sideways with it so old signals stay lined up with the scale.

## Phones and small tablets (6 Dec 2026)

- **Flat (I/Q mode):** a new **Flat** tickbox under the waterfall, on by default. It learns the shape of the noise floor and takes it out, so the broad hump the QMX makes at the I/Q centre and the roll-off at the band edges become plain, even noise. Narrow signals, and steady lines such as a comb of birdies, are left at full strength. Display only: the receiver audio is not touched. Saved with **Share My Setup**.
- **CAT survives USB hiccups:** over WebUSB on a phone, the USB link can stumble briefly, for example when Android opens the QMX's sound card. Radio Room used to treat any read error as "radio unplugged" and dropped CAT. It now picks up a fresh stream and carries on, and only disconnects when the radio has really gone. The CAT log notes each hiccup.
- **Receive audio muted on Android:** Android sends all of Chrome's sound into the QMX's USB sound card, and in DIGI mode the QMX transmits when audio arrives over USB. In I/Q mode, Radio Room's own receiver audio was loud enough to key the radio, and the phone then lost the QMX (CAT and audio both dropped). On Android, receive audio now ends in a silent stage: the displays and meters keep working, and you listen at the QMX's headphone socket. The voice keyer still sends its audio to the QMX.
- **CAT on Android:** Chrome for Android has no usable Web Serial for USB, so on Android Radio Room now reaches the QMX over WebUSB instead (Google's web-serial-polyfill, built in). Connect the QMX with a USB-C OTG cable and tap **Connect**. The CAT log then says *Connected to the QMX by USB (WebUSB)*. On a PC nothing changes.

- On screens up to 900 px wide, Radio Room now uses a phone layout instead of the 1400 px desktop panel, which used to be cut off at the right.
  - The Radio tab's panels are stacked in one column, in the order you use them: Connection, frequency display, VFO & Transmit, Mode, Meter, Spectrum and Waterfall, Band and Main Tuning, Gain, Autotune.
  - The other tabs stack their columns the same way, and every tab scrolls normally.
  - The frequency display scales to the screen width, so all 16 characters fit.
  - Rows of buttons share the width instead of pushing the last one off the edge.
  - In the QSO logger, the UTC time sits on its own line, so it no longer squeezes the Log QSO and Clear buttons.
- Removed three old mobile style blocks. They began with HTML comments inside the CSS, so browsers had always ignored them.
- The desktop layout is unchanged.

## Radio tab: new layout

- The tab is now a fixed grid laid out like a transceiver front panel.
  - Top row: Serial, Mode, VFO & Transmit, a large frequency display, and a meter.
  - Below: Gain, Autotune, Spectrum and Waterfall, Band, and Main Tuning.
- The connection status and clock now sit at the top of the VFO & Transmit panel.
- The Controls panel is renamed **Gain**, with its knobs stacked in one column.
- The Tuning Step panel is renamed **Autotune**. The Step box has moved under the tuning knob.
- **Panels Unlocked** has moved to the right-hand end of the tab bar.
- Panels can still be dragged between the boxes of the grid, and the arrangement is saved.
- **Quick Controls** has moved to the top of the Audio & DSP tab, since most of its knobs repeat those on the Radio tab.

## New analogue meter

- An amber analogue meter with **Signal**, **SWR** and **Power** scales.
- It uses the S-meter, SWR and power readings the program already receives over CAT.
- The chosen scale is remembered.

## New spectrum and waterfall

- The scale shows real radio frequencies, in the QMX display style (14,312,00).
- **Audio** view: the receiver's audio across about 3.2 kHz, shown as radio frequency for USB, LSB, CW and Digi.
- **I/Q 48 kHz** view: 48 kHz of the band. The scale stays put while a yellow line follows the dial, and the view re-centres when the dial nears an edge.
- **Click-to-tune** on the spectrum or waterfall. Clicking a station in the I/Q view tunes to it, and the view stays at 48 kHz (see the 27 Nov entry).
- Hovering shows the frequency under the mouse.
- The levels set themselves automatically, and the receive passband is shaded.
- **Audio | I/Q 48 kHz** and **Start/Stop** buttons are in the Spectrum panel header.
- An **I/Q offset** box (default 12,000 Hz) sets where the dial sits relative to the centre of the I/Q band.

## PC receiver in I/Q mode

- In I/Q mode the QMX sends no demodulated audio. The PC now demodulates the station at the dial itself, for USB, LSB, CW (at the set pitch), Digi and AM.
- It uses an FFT filter that suppresses the opposite sideband by about 100 dB, plus automatic gain.
- The AF Gain knob sets the volume.
- It replaces the old raw I-channel output.

## AM mode

- An **AM** button sends `MD5`, and an `MD5` reply from the radio is recognised.

## Faster tuning dial

- Only the latest dial position is sent, so a fast spin no longer queues up commands.
- The AF-gain restore command is sent once, when tuning stops, instead of after every step.
- Status polling drops to the S-meter only while the dial is moving.
- A new **Rate** setting (1×, 2×, 4×, 8×) sets how far one turn of the dial tunes.

## Share My Setup (Settings tab)

- **Save settings** writes the layout, panel visibility, colours, step, dial rate, I/Q offset, meter choice and click-to-tune setting to a small `.json` file.
- **Load settings** applies such a file and restarts the program.
- Log, memories, callsign, messages and recent frequencies are never included.

## Fixes

- **I/Q mode never switched on in the radio.** The commands `Q9;1;` and `Q9;0;` became garbled; they are now `Q91` and `Q90`. Stopping an I/Q stream now puts the radio back to normal audio.
- **START AUDIO in Quick Controls** now follows the chosen spectrum mode.
- **The microphone permission pop-up appeared on every mode switch.** Audio and I/Q now share one input stream. It is only requested again for a different input device, and released a few seconds after Stop.
- **The frequency box kept changing width.** The page scrollbar is now always shown, the top-row boxes no longer get scrollbars of their own, and the display lines are fixed at 16 characters. LCD symbol codes are shown as spaces.

## Start-up errors fixed

Version 1 showed four errors at start-up. Each came from code wiring up a dialog or button that was missing from the page, and each error stopped the rest of that setup.

- **Memory system:** the memory edit dialog has been rebuilt.
  - Memory buttons now show their stored frequencies at start-up, and Recall is the default mode.
  - **Edit** mode and right-clicking a memory button now open the dialog: frequency, mode, band and label.
- **CW keyer:** the CW message edit dialog has been rebuilt, with label, message and a character count.
  - These were never switched on before and now work: CW **Export**, **Import** and **Clear All**, **Enter** to store a message, the second CW speed knob, and the second keyer-mode toggle.
- **Panel visibility:** there is a new **⚙** button in the tab bar.
  - It opens the Settings tab with the Panel Visibility panel showing, even if that panel was hidden; a second click hides it.
- **Zoom controls:** this version has no zoom bar, so the setup now skips it quietly. The browser's own Ctrl +/– zoom and F11 work as before.

## Not changed

- The Spectrum & DSP panel, with its own small waterfall, and the S-Meter & SWR panel are still on the Audio & DSP tab.

## QRM_Fusion_Tabbed3 — 26 Nov 2026

- **LCD follows the tuning dial:** while the dial was turning, the app polled only the S-meter, so the large LCD (the QMX's own display, read with `LC`) froze until you stopped. It now keeps reading the LCD during tuning, about 12 times a second. The slower status commands (IF, SWR, power, keyer speed, RIT) still pause while you tune, so the link stays free for the frequency commands.
- **No microphone request at startup:** the app used to open the microphone briefly on start, just to read the audio device names, so Chrome asked for permission before you had done anything. Now it asks only when you press Start (audio or I/Q) or the Refresh button. Until then the device lists say "(names appear when you press Start or ↻)".
- **Audio devices remembered:** the input and output you choose are remembered by name and picked again next time, instead of always the first device in the list.
- **Day / night display:** a new 🌙 button in the tab bar switches between **Normal**, **Night (red)** and **Night (amber)**. Night modes dim the whole screen and turn it red or amber, which keeps your night vision in a dark shack. The meter, spectrum and waterfall are included. In Settings → Theme Colors there is also a **Brightness** slider (15–100%), with a second one in the tab bar next to the 🌙 button so it is always to hand and **Night automatically** with from/to times (e.g. 20:00 to 07:00) and a choice of red or amber. Picking a mode by hand switches the automatic timer off. All of this is saved, and included in Share My Setup.
- **Three-scale analogue meter:** the meter face now shows all three scales at once, like a multi-scale rig meter:
  - **S-meter** on top, read by the needle (S1 to S9+60, red above S9)
  - **Power out (PO)** under it. A small choice in the meter header sets the scale: **PO 5 W** (ticks every 0.5 W, every watt labelled) for the standard QMX, or **PO 12 W** (ticks every 0.5 W, every 2 W labelled) for a QMX with 8 BS170s. The choice is remembered and included in Share My Setup.
  - **SWR** at the bottom, on a colour band: green from 1 to 1.5, orange from 1.5 to 3 (darker towards 3), light red to dark red from 3 to 5, dark red above
  - SWR and power each have their own sliding **I** marker that follows the reading in real time, with a faint peak mark that holds the highest value for 1.5 s and then falls back. The markers only appear while there is an SWR or power reading, so not on receive.
  - Readings: S-meter bottom left; SWR (with a square in its band colour) and power bottom right.
  - The Signal / SWR / Power buttons have gone, since all three are always shown.
  - The meter is drawn at double resolution so the small labels stay sharp.
- **Panel moving works offline:** SortableJS, the library that drags the panels, used to be fetched from the internet at every start, always as the newest version. Version 1.15.7 is now embedded in the HTML (MIT licence, notice kept in the file), so panel moving works without internet and can't be broken by a future SortableJS release. If it were ever missing, panel moving now switches itself off quietly instead of causing an error.
- **Unused dsp.js removed:** the program loaded the dsp.js library from the internet but never used it. All the FFT work is the program's own code.
- **Recording without lame.min.js:** `lame.min.js` (MP3 encoder, LGPL-3.0) stays a separate file, as LAME's licence notes ask. It is now optional: next to the HTML, the Record button saves MP3 as before; without it, recordings are saved as standard WAV (16-bit, 48 kHz mono, about 5 MB per minute), which any free audio program can turn into MP3. Loud audio is now clipped cleanly instead of wrapping round into a harsh crackle.
- **One permission pop-up when starting audio:** the first Start after opening the page asked for the microphone twice: once to read the device names, then again to open the input. Chrome doesn't remember "Allow" for a page opened from a file, so each request showed the pop-up. Now one request opens the input chosen last time and also reveals the device names.
- **Direct frequency entry is easier to find:** clicking the frequency display always opened an entry pad, but nothing showed it. Now:
  - The display has a hint in its corner, **"⌨ Click or type to enter a frequency"**, which brightens when the mouse is over the display. The display also glows and shows a pointing hand.
  - **Just type:** pressing a digit anywhere (outside text fields) opens the pad with that digit already in it, so typing `7074` and Enter tunes straight there.
  - With the keyboard, Tab to the display and press Enter or Space.

## Renamed: Radio Room for QMX — 27 Nov 2026

The program is now called **Radio Room for QMX** (file `Radio_Room_for_QMX.html`), after the ship's radio room. The name is shown in the browser tab, in the heading ("RADIO ROOM — for the QRP Labs QMX") and on the LCD at start-up. Share My Setup now saves `radio-room-setup.json`, and setup files saved under the old name (QMX Fusion) still load. Saved settings, layouts, logs and memories carry over unchanged.

## 27 Nov 2026

- **Baud rate box removed:** the QMX connects as a USB virtual COM port, so a baud rate doesn't apply and data moves at USB speed (thanks to Hans G0UPL for pointing this out). The Serial panel is now called **Connection** and just says "QMX by USB". Chrome still needs a number to open a serial port, so the program passes one quietly; the QMX ignores it.
- **Audio spectrum fills with the passband:** in the Audio view only the receive filter's passband carries anything, so the view now spans just that, plus a sliver either side: about 500 Hz in CW, 2.6 kHz in USB/LSB, 2.9 kHz in DIGI, and the 3 kHz above the carrier in AM. The level range is set from inside the passband, with the top of the noise on the baseline, so only real signals stand up. The I/Q 48 kHz view is unchanged; use it to watch the wider band.
- **Click-to-tune keeps the I/Q view:** clicking a station in the I/Q 48 kHz view used to switch back to the Audio view, which looked like a bug. That dated from before the PC receiver existed. Now the click just tunes: the 48 kHz overview stays, and the PC receiver plays the station at once. Press AUDIO to hear the radio's own audio instead.
- **Only the bands your QMX has:** on connect, Radio Room reads the radio's own band table (the same 16 band slots the Backup & Restore app reads) and hides band buttons the radio doesn't have, e.g. a QMX 60–15 m shows only 60, 40, 30, 20, 17 and 15 m. If the table can't be read (older firmware), all buttons stay, as before. On disconnect, all buttons come back.

## 28 Nov 2026

- **CW DSP filter fixed in I/Q mode:** ticking "CW DSP Filter ON" while the spectrum was in I/Q mode cut the sound, and the box would not tick; only STOP/START brought the audio back. The filter tried to rebuild the Audio-mode wiring, which doesn't exist in I/Q mode. It now slots in just before the speakers, so it filters the radio's audio in Audio mode and the PC receiver in I/Q mode. It also stays on after STOP/START. (Thanks to the user who reported it.)
- **SSB DSP filter and auto notch in I/Q mode:** these still work in Audio mode only. In I/Q mode they now say so beside the switch ("press AUDIO on the Spectrum first") instead of cutting the sound.
- **Band buttons always change band:** Radio Room remembers the last frequency on each band, but it could file a frequency under the wrong band (at start-up it assumes 20 m until the radio reports). A 40 m frequency then ended up as the "last 20 m frequency", and pressing 20m stayed on 40 m. Frequencies are now filed under the band they belong to, and a wrongly stored one is replaced by a normal frequency for that band (e.g. 14.060 MHz on 20 m).
- **I/Q view correct in CW mode:** in CW mode the QMX's I/Q band sits 12 kHz *plus the CW pitch* below the dial (12.7 kHz at a 700 Hz pitch), not 12 kHz as Radio Room assumed. CW signals in the I/Q view were labelled a pitch's width off, so clicking one tuned the radio just beside it: the PC receiver played it, but the radio itself heard nothing in Audio mode. The spectrum, click-to-tune and the PC receiver now add the CW pitch in CW mode. The pitch used is the **Target pitch** setting, which should match the QMX's own CW sidetone setting. Other modes (USB, LSB, DIGI, AM) are unchanged.
- **I/Q offset warning:** the I/Q offset box must stay at 12000 for the QMX (the CW pitch is added automatically in CW mode). Any other value labels every signal in the I/Q view at the wrong frequency, so the box now turns orange and shows **"⚠ QMX uses 12000 — reset"**. One click on *reset* puts it right.
- **CW DSP filter rebuilt:** the old filter was so gentle that the bandwidth settings sounded almost the same: at "200 Hz", a station 300 Hz away was only about 7 dB quieter. It is now four band-pass stages in a row, centred on the target pitch, with steep sides. At 50 Hz, a station 100 Hz away is 23–26 dB quieter and one 300 Hz away over 50 dB; at 200 Hz the edges sit right at ±100 Hz. The first menu entry, labelled "300 Hz (Native)" but actually setting 100 Hz, now really is 300 Hz. The filter works on the PC's audio only; the radio's headphone jack always has the QMX's own filter.
- **RF gain in I/Q mode:** in I/Q mode the radio sends the raw samples from before its own gain stages, so the RF Gain knob had no effect on the PC receiver. The PC receiver now applies it: turning it down lowers the background noise and weak signals, while strong signals keep their volume (63 dB = unchanged; range −33 to +17 dB).
