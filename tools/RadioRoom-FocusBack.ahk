; RadioRoom-FocusBack.ahk  -  helper for Radio Room for QMX
; ---------------------------------------------------------------
; When you click a station in Radio Room's spectrum or waterfall, Windows
; brings the browser to the front, so your logger (for example N1MM Logger+)
; loses the keyboard. With "Focus back to logger" ticked in Radio Room, this
; little script notices the click and switches straight back to the program
; you were using before.
;
; Needs AutoHotkey v2 (free): https://www.autohotkey.com
; Install it, then double-click this file. A green "H" appears by the clock.
; To start it with Windows, put a shortcut to this file in the Startup folder
; (press Win+R, type  shell:startup  and press Enter).
; To stop it: right-click the green "H" and choose Exit.

#Requires AutoHotkey v2.0
#SingleInstance Force
Persistent

lastOther := 0
SetTimer(Watch, 80)

Watch() {
    global lastOther
    try {
        hwnd := WinGetID("A")
        title := WinGetTitle(hwnd)
        cls := WinGetClass(hwnd)
    } catch {
        return
    }
    if InStr(title, "Radio Room for QMX") {
        ; Radio Room puts "↩" in front of its title for a moment after a click on a station
        if InStr(title, "↩") && lastOther && WinExist(lastOther)
            WinActivate(lastOther)
        return
    }
    ; remember the last real program window (not the desktop, taskbar or a menu)
    if (title != "") && !(cls ~= "^(Shell_TrayWnd|Shell_SecondaryTrayWnd|Progman|WorkerW|#32768|NotifyIconOverflowWindow)$")
        lastOther := hwnd
}
