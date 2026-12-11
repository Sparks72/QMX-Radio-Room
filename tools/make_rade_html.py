# Usage: python3 tools/make_rade_html.py <rade-tx index.html> rade.html
# Builds Radio Room's rade.html from the live rade-tx page, adding a bridge that uses
# Radio Room's own CAT connection when the page is shown inside Radio Room.
import sys
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new):
    global s
    assert s.count(old) == 1, (old[:60], s.count(old))
    s = s.replace(old, new)

rep('''    <h1>RADE V1 Transceiver</h1>''', '''    <h1>RADE V1 Transceiver</h1>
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
    writer = { write: async bytes => {
      const t = new TextDecoder().decode(bytes);
      for (const c of t.split(';')){ const k = c.trim(); if (k) await RR.sendCommand(k); }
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
}
'''
rep('''// never leave the rig keyed
window.addEventListener('pagehide', () => { unkeyRig(); });''', BRIDGE + '''// never leave the rig keyed
window.addEventListener('pagehide', () => { unkeyRig(); });''')
open(out, 'w', encoding='utf-8').write(s)
print('ok', len(s))
