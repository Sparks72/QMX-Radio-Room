#!/usr/bin/env python3
"""Put the RADE V1 transceiver (rade-tx) inside Radio Room's index.html.

Usage:  python3 tools/embed_rade.py <rade-tx index.html> <rade-tx LICENSE> <rade-tx THIRD_PARTY_LICENSES.md> index.html

The rade-tx page gets a bridge so that, shown in Radio Room's RADE tab, it uses
Radio Room's CAT connection. It is stored in index.html as one JavaScript string
(window.RADE_PAGE) and shown in the tab through an iframe's srcdoc, which keeps it
part of Radio Room's own page, so the bridge works from GitHub Pages and from disk.
Run it again with a new rade-tx release to update RADE; it replaces the old copy.
"""
import json, re, sys, html

rade_src, lic_src, third_src, rr_path = sys.argv[1:5]
page = open(rade_src, encoding='utf-8').read()

def rep(s, old, new):
    assert s.count(old) == 1, (old[:60], s.count(old))
    return s.replace(old, new)

page = rep(page, '''    <h1>RADE V1 Transceiver</h1>''', '''    <h1>RADE V1 Transceiver</h1>
    <p id="rrNote" class="ok" style="display:none">Inside Radio Room: keying, tuning and the sideband go through Radio Room's connection to the QMX.</p>''')

BRIDGE = r'''
/* ---------- inside Radio Room: use its CAT connection ------------------------
   Radio Room already holds the QMX's serial port, and a port can only be opened
   once. So when this page is shown in Radio Room's RADE tab, commands go through
   Radio Room (window.parent.qmxInterface.sendCommand) and the rig's replies come
   back through Radio Room's reply handler (radeReplyHook). */
const RR = (() => { try { return window.parent !== window && window.parent.qmxInterface ? window.parent.qmxInterface : null; } catch { return null; } })();
if (RR){
  window.radeEmergency = () => emergencyStop();
  $('catBtn').style.display = 'none'; showBaudBox(false);
  $('rrNote').style.display = '';
  const rrNotConnected = () => catNote('Connect the radio in Radio Room first (Connect Serial on the Radio tab).', 'err');
  const bridgeOn = () => {
    port = { radioRoom: true }; catIsBridge = false; catGotReply = false; catLink = 'Using Radio Room’s connection';
    const bare = id => ($(id).value || '').replace(/;/g, '').trim().toUpperCase();
    writer = { write: async bytes => {
      const t = new TextDecoder().decode(bytes);
      for (const c of t.split(';')){
        const k = c.trim(); if (!k) continue;
        // Radio Room's own speakers would play the band, our own signal included, while
        // RADE transmits: mute them on key, as Radio Room does for its own transmit.
        if (k.toUpperCase() === bare('keyCmd')) { try { RR.muteAudioOutput(); } catch {} }
        await RR.sendCommand(k);
        if (k.toUpperCase() === bare('unkeyCmd')) { try { RR.unmuteAudioOutput(); } catch {} }
      }
    } };
    RR.radeReplyHook = r => { try { catReply(r); } catch {} };
    catNote(catLink, 'ok');
    cat($('unkeyCmd').value);
    tuneStart();
  };
  const bridgeOff = () => { tuneStop(); try { RR.radeReplyHook = null; } catch {} port = writer = null; rrNotConnected(); };
  setInterval(() => {
    let up = false; try { up = !!(RR.connected && RR.writer); } catch {}
    if (up && !writer) bridgeOn(); else if (!up && writer) bridgeOff();
  }, 1000);
  let up0 = false; try { up0 = !!(RR.connected && RR.writer); } catch {}
  if (up0) bridgeOn(); else rrNotConnected();
  // the tab was opened on purpose: find the audio devices without waiting for a click
  setTimeout(() => { if ($('outSel').disabled && !tx.on) findDevices(); }, 1500);
}
'''
# Read the device list while the microphone is still open. Chrome only gives device
# names while capture is running or the permission is remembered; opened from disk it
# is not remembered, so stopping first left nameless "audioinput 1" entries.
page = rep(page, '''    const s = await navigator.mediaDevices.getUserMedia({ audio: true });   // labels need permission
    s.getTracks().forEach(t => t.stop());
  } catch (e){
    $('engine').textContent = 'Microphone permission is needed: ' + e.message; $('engine').className = 'err'; return;
  }
  const all = await navigator.mediaDevices.enumerateDevices();''', '''    var permStream = await navigator.mediaDevices.getUserMedia({ audio: true });   // labels need permission
  } catch (e){
    $('engine').textContent = 'Microphone permission is needed: ' + e.message; $('engine').className = 'err'; return;
  }
  let all;
  try { all = await navigator.mediaDevices.enumerateDevices(); }   // while the microphone is open, so the names are given
  finally { permStream.getTracks().forEach(t => t.stop()); }
  if (all.some(d => d.kind === 'audioinput') && !all.some(d => d.label)){
    $('engine').textContent = 'Chrome did not give the names of the sound devices, so the QMX cannot be told from your speakers. '
      + 'Click the padlock or tune icon left of the address, set Microphone to Allow, reload, and open the RADE tab again.';
    $('engine').className = 'err';
  }''')

# The ordinary arrow over the tuning knob, not a hand.
page = rep(page, '#knob{position:absolute;inset:0;border-radius:50%;cursor:grab;', '#knob{position:absolute;inset:0;border-radius:50%;cursor:default;')
page = rep(page, '#knob:active{cursor:grabbing}', '#knob:active{cursor:default}')

# Never transmit with no "To rig" device chosen: the browser would send RADE to the
# default output (the speakers) at full level, and the rig would get nothing.
GUARD = r'''
function toRigMissing(){
  const v = $('outSel').value;
  if (!v) {
    $('engine').textContent = 'Choose the audio devices first: click “Find audio devices”, then set To rig to the QMX. '
      + 'Without it, RADE would go to your speakers instead of the radio.';
    $('engine').className = 'err';
    return true;
  }
  if ($('engine').textContent.startsWith('Choose the audio devices')){ $('engine').textContent = 'RADE V1 encoder ready.'; $('engine').className = 'ok'; }
  return false;
}
$('outSel').addEventListener('change', () => { if ($('outSel').value) toRigMissing(); });
'''
page = rep(page, '''async function startOver(){
  if (tx.on || !E) return;''', GUARD + '''async function startOver(){
  if (tx.on || !E) return;
  if (toRigMissing()) return;
  if (window.parent !== window && $('usePtt').checked && !writer){        // inside Radio Room, with no CAT: nothing would key the rig
    $('engine').textContent = 'The QMX is not connected, so it cannot be keyed: press Connect Serial on Radio Room’s Radio tab first.';
    $('engine').className = 'err';
    return;
  }''')
page = rep(page, '''async function playFile(){
  if (!fileRade || tx.on) return;''', '''async function playFile(){
  if (!fileRade || tx.on) return;
  if (toRigMissing()) return;''')

page = rep(page, '''// never leave the rig keyed
window.addEventListener('pagehide', () => { unkeyRig(); });''', BRIDGE + '''// never leave the rig keyed
window.addEventListener('pagehide', () => { unkeyRig(); });''')

# One JavaScript string. Inside a <script> the HTML parser only stops at "</script",
# and "<!--" can change how it reads on; neither may appear, so both are escaped
# ("<\/" and "<\!--" read back as "</" and "<!--" in JavaScript).
js = json.dumps(page, ensure_ascii=True).replace('</', '<\\/').replace('<!--', '<\\!--')
assert '</script' not in js.lower() and '<!--' not in js
block = ('<script id="rade-page-data">\n/* RADE V1 transceiver (github.com/sparks72/rade-tx), shown in the RADE tab. '
         'Built by tools/embed_rade.py; do not edit by hand. */\nwindow.RADE_PAGE = ' + js + ';\n</script>\n')

lic = ('RADE V1 Transceiver (rade-tx)\n\n' + open(lic_src, encoding='utf-8').read()
       + '\n\n' + open(third_src, encoding='utf-8').read())
lic_block = '<pre id="radeLicText">' + html.escape(lic) + '</pre>'

rr = open(rr_path, encoding='utf-8').read()
rr = re.sub(r'<script id="rade-page-data">.*?</script>\n', '', rr, flags=re.S)   # an older copy
rr = re.sub(r'<pre id="radeLicText">.*?</pre>', lic_block, rr, flags=re.S)
i = rr.rfind('</body>')
assert i > 0
rr = rr[:i] + block + rr[i:]
open(rr_path, 'w', encoding='utf-8').write(rr)
print('RADE page embedded:', len(js), 'chars; index.html now', len(rr.encode('utf-8')), 'bytes')
