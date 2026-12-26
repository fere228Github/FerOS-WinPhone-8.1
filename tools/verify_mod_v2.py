import hivex, os

MOUNT = '/mnt/feros-mnt'
CFG = MOUNT + '/Windows/system32/config/'

def h(name): return hivex.Hivex(CFG + name)
def child(hh, node, name):
    for n in hh.node_children(node):
        nm = hh.node_name(n)
        if isinstance(nm, bytes): nm = nm.decode('utf-8', 'replace')
        if nm.lower() == name.lower(): return n
    return None
def node(hh, path):
    n = hh.root()
    for p in path:
        n = child(hh, n, p)
        if n is None: return None
    return n
def val(hh, path, name):
    n = node(hh, path)
    if n is None: return 'NO_KEY'
    for v in hh.node_values(n):
        k = hh.value_key(v)
        if k.lower() == name.lower():
            t, d = hh.value_value(v)
            if t == 4: return int.from_bytes(d, 'little')
            if t == 1: return d.decode('utf-16le', 'replace').rstrip('\0')
            return d
    return 'NO_VALUE'

sy = h('SYSTEM'); sw = h('SOFTWARE')
print('Telemetry policy:', val(sw, ['Microsoft','PolicyManager','current','System'], 'AllowTelemetry'))
for svc in ['DiagTrack','dcpsvc','DuSvc','UpdateMgrSvc','bmrsvc','bmr2monitorsvc','NcsdPluginSvc','DataCollection','DiagnosticSvc','FeedbackSvc','telrepsvc','CGSvc']:
    print(f'{svc:20} Start =', val(sy, ['ControlSet001','Services',svc], 'Start'))

for rel in [
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/GameHub.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/care.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Messenger.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/selfie.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Yandex.xap',
    'PROGRAMS/CommonFiles/Xaps/OneDriveWPB.xap',
    'PROGRAMS/CommonFiles/Xaps/Vkontakte.xap',
    'PROGRAMS/CommonFiles/Xaps/LitRes.xap',
    'PROGRAMS/CommonFiles/Xaps/cinemagraph.xap',
    'PROGRAMS/CommonFiles/Xaps/XboxMusic.Retail.xap',
    'PROGRAMS/CommonFiles/Xaps/nokiacamera.xap',
]:
    print('EXISTS' if os.path.exists(os.path.join(MOUNT, rel)) else 'ABSENT', rel)
