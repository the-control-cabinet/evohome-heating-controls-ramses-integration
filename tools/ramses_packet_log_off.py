# pktoff2.py - switch the RAMSES packet log OFF through ramses_cc's own options flow (packet_log step):
# packet_log_path set to empty, everything else unchanged. If ramses_cc rejects an empty path it answers with a
# form error and NOTHING is saved. Then checks whether today's packet_log.log is still being written.
import os, json, glob, shutil, urllib.request
TOKEN = os.environ.get('SUPERVISOR_TOKEN')
if not TOKEN: raise SystemExit('SUPERVISOR_TOKEN not set in this shell - nothing changed')
BASE = 'http://supervisor/core/api'
def req(method, path, body=None):
    r = urllib.request.Request(BASE + path, method=method, data=json.dumps(body).encode() if body is not None else None,
                               headers={'Authorization': 'Bearer ' + TOKEN, 'Content-Type': 'application/json'})
    with urllib.request.urlopen(r, timeout=30) as f:
        t = f.read().decode(); return json.loads(t) if t else {}
import time
entries = req('GET', '/config/config_entries/entry?domain=ramses_cc')
eid = entries[0]['entry_id']
flow = req('POST', '/config/config_entries/options/flow', {'handler': eid}); fid = flow['flow_id']
flow = req('POST', '/config/config_entries/options/flow/' + fid, {'next_step_id': 'packet_log'})
if flow.get('step_id') != 'packet_log':
    req('DELETE', '/config/config_entries/options/flow/' + fid); raise SystemExit('unexpected step %s - cancelled, nothing changed' % flow.get('step_id'))
cur = {f['name']: (f.get('description') or {}).get('suggested_value', f.get('default')) for f in flow.get('data_schema', [])}
new = {k: v for k, v in cur.items() if v is not None}
new['packet_log_path'] = ''
print('submitting: %s' % json.dumps(new))
res = req('POST', '/config/config_entries/options/flow/' + fid, new)
print('result: type=%s errors=%s' % (res.get('type'), res.get('errors')))
if res.get('type') != 'create_entry':
    try: req('DELETE', '/config/config_entries/options/flow/' + fid)
    except Exception: pass
    raise SystemExit('NOT saved (ramses_cc did not accept an empty path) - send this output to Claude')
print('saved. ramses_cc reloads itself; waiting 150 s to see whether the log keeps growing...')
f = '/config/ramses_rf_logs/packet_log.log'
s0 = os.path.getsize(f) if os.path.exists(f) else None; time.sleep(150)
s1 = os.path.getsize(f) if os.path.exists(f) else None
e = req('GET', '/config/config_entries/entry?domain=ramses_cc')[0]
print('ramses_cc state now: %s' % e.get('state'))
print('packet_log.log size %s -> %s bytes: %s' % (s0, s1, 'STOPPED' if s0 == s1 else 'still growing (flush is every 60 s; re-check in a few minutes)'))
