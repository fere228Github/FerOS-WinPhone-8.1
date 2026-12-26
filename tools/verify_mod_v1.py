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
            if t == 4:
                return int.from_bytes(d, 'little')
            if t == 1:
                return d.decode('utf-16le', 'replace').rstrip('\0')
            return d
    return 'NO_VALUE'

sw = h('SOFTWARE'); sy = h('SYSTEM'); df = h('DEFAULT')
checks = [
    (sw, ['Microsoft','PolicyManager','current','System'], 'AllowTelemetry'),
    (sw, ['Microsoft','PolicyManager','default','System','AllowTelemetry'], 'Value'),
    (sw, ['OEM','Nokia','Analytics'], 'ConsentStatus'),
    (sw, ['OEM','Nokia','Feedback'], 'UiConfig'),
    (sw, ['OEM','Nokia','NokiaSvcHost','Plugins','FeedbackSvc','FeedbackSvc'], 'Enabled'),
    (sw, ['Policies','Microsoft','Windows','AdvertisingInfo'], 'DisabledByGroupPolicy'),
    (sw, ['Microsoft','Windows','CurrentVersion','AdvertisingInfo'], 'Enabled'),
    (sw, ['Policies','Microsoft','SQMClient','Windows'], 'CEIPEnable'),
    (sw, ['Microsoft','Windows','CurrentVersion','DeviceUpdate','Agent','Client'], 'AutoDownload'),
    (sw, ['Microsoft','Windows','CurrentVersion','DeviceUpdate','Agent','Client'], 'AutoScan'),
    (sw, ['Microsoft','Windows','CurrentVersion','DeviceUpdate','Agent','Client'], 'ScheduledUpdateEnabled'),
    (sw, ['Microsoft','Windows','CurrentVersion','DeviceUpdate','Agent','Reporting'], 'DisableReporting'),
    (sw, ['Microsoft','Windows','CurrentVersion','DeviceUpdate','Agent','Reporting'], 'DisableMOReports'),
    (sw, ['Microsoft','Windows','CurrentVersion','DeviceUpdate','Agent','Reporting'], 'DisableUpload'),
    (sy, ['ControlSet001','Services','DataCollection'], 'Start'),
    (sy, ['ControlSet001','Services','DiagnosticSvc'], 'Start'),
    (sy, ['ControlSet001','Services','FeedbackSvc'], 'Start'),
    (sy, ['ControlSet001','Services','telrepsvc'], 'Start'),
    (sy, ['Platform','DeviceTargetingInfo'], 'PhoneFriendlyName'),
    (sy, ['Platform','DeviceTargetingInfo'], 'PhoneManufacturerDisplayName'),
    (sy, ['Platform','DeviceTargetingInfo'], 'PhoneModelName'),
    (sy, ['Platform','DeviceTargetingInfo'], 'PhoneOEMSupportLink'),
    (sy, ['Platform','DeviceTargetingInfo'], 'PhoneManufacturerModelName'),
    (df, ['Software','Microsoft','Internet Explorer','Geolocation'], 'BlockAllWebsites'),
]
for hh, path, name in checks:
    print(f'{"/".join(path)} :: {name} = {val(hh, path, name)!r}')

for rel in [
    'PROGRAMS/CommonFiles/Xaps/GameHub.xap',
    'PROGRAMS/CommonFiles/Xaps/FacebookWPB.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/feedback.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Wechat.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_Wechat_001.provxml',
    'PROGRAMS/CommonFiles/Xaps/nokiacamera.xap',
    'PROGRAMS/CommonFiles/Xaps/bingweather.xap',
]:
    print('EXISTS' if os.path.exists(os.path.join(MOUNT, rel)) else 'ABSENT', rel)
