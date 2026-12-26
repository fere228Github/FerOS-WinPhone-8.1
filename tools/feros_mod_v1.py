import hivex, struct, os, sys

MOUNT = '/mnt/feros-mnt'
CFG = MOUNT + '/Windows/system32/config/'

def open_hive(name, write=False):
    return hivex.Hivex(CFG + name, write=write)

def child(h, node, name):
    for n in h.node_children(node):
        nm = h.node_name(n)
        if isinstance(nm, bytes):
            nm = nm.decode('utf-8', 'replace')
        if nm.lower() == name.lower():
            return n
    return None

def get_node(h, path, create=False):
    n = h.root()
    for part in path:
        c = child(h, n, part)
        if c is None:
            if not create:
                return None
            c = h.node_add_child(n, part)
        n = c
    return n

def set_dword(h, path, name, value, create_key=False):
    n = get_node(h, path, create_key)
    if n is None:
        raise RuntimeError('missing key: ' + '\\'.join(path))
    h.node_set_value(n, {'key': name, 't': 4, 'value': struct.pack('<I', value)})
    print(f'  DWORD {"/".join(path)} :: {name} = {value}')

def set_sz(h, path, name, value, create_key=False):
    n = get_node(h, path, create_key)
    if n is None:
        raise RuntimeError('missing key: ' + '\\'.join(path))
    data = (value + '\0').encode('utf-16le')
    h.node_set_value(n, {'key': name, 't': 1, 'value': data})
    print(f'  SZ    {"/".join(path)} :: {name} = {value!r}')

def apply_software():
    print('SOFTWARE:')
    h = open_hive('SOFTWARE', True)
    set_dword(h, ['Microsoft', 'PolicyManager', 'current', 'System'], 'AllowTelemetry', 0)
    set_dword(h, ['Microsoft', 'PolicyManager', 'default', 'System', 'AllowTelemetry'], 'Value', 0)
    set_sz(h, ['OEM', 'Nokia', 'Analytics'], 'ConsentStatus', '0')
    set_sz(h, ['OEM', 'Nokia', 'Feedback'], 'UiConfig', '0')
    set_dword(h, ['OEM', 'Nokia', 'NokiaSvcHost', 'Plugins', 'FeedbackSvc', 'FeedbackSvc'], 'Enabled', 0)
    set_dword(h, ['Policies', 'Microsoft', 'Windows', 'AdvertisingInfo'], 'DisabledByGroupPolicy', 1)
    set_dword(h, ['Microsoft', 'Windows', 'CurrentVersion', 'AdvertisingInfo'], 'Enabled', 0)
    set_dword(h, ['Policies', 'Microsoft', 'SQMClient', 'Windows'], 'CEIPEnable', 0)
    set_dword(h, ['Policies', 'Microsoft', 'SQMClient', 'windowsphone'], 'CEIPEnable', 0)
    client = ['Microsoft', 'Windows', 'CurrentVersion', 'DeviceUpdate', 'Agent', 'Client']
    set_dword(h, client, 'AutoDownload', 0)
    set_dword(h, client, 'AutoScan', 0)
    set_dword(h, client, 'ScheduledUpdateEnabled', 0)
    rep = ['Microsoft', 'Windows', 'CurrentVersion', 'DeviceUpdate', 'Agent', 'Reporting']
    set_dword(h, rep, 'DisableReporting', 1)
    set_dword(h, rep, 'DisableMOReports', 1)
    set_dword(h, rep, 'DisableUpload', 1)
    h.commit(None)

def apply_system():
    print('SYSTEM:')
    h = open_hive('SYSTEM', True)
    for cs in ['ControlSet001', 'ControlSet002', 'ControlSet003']:
        if child(h, h.root(), cs) is None:
            continue
        for svc in ['DataCollection', 'DiagnosticSvc', 'FeedbackSvc', 'telrepsvc']:
            n = get_node(h, [cs, 'Services', svc])
            if n is not None:
                set_dword(h, [cs, 'Services', svc], 'Start', 4)
    # Branding (display strings only; hardware IDs are left intact)
    dt = ['Platform', 'DeviceTargetingInfo']
    set_sz(h, dt, 'PhoneFriendlyName', 'FerOS WinPhone 8.1')
    set_sz(h, dt, 'PhoneManufacturerDisplayName', 'FerOS')
    set_sz(h, dt, 'PhoneModelName', 'FerOS WinPhone 8.1')
    set_sz(h, dt, 'PhoneOEMSupportLink', 'https://github.com/fere228Github/FerOS-WinPhone-8.1')
    h.commit(None)

def apply_default():
    print('DEFAULT:')
    h = open_hive('DEFAULT', True)
    set_dword(h, ['Software', 'Microsoft', 'Internet Explorer', 'Geolocation'], 'BlockAllWebsites', 1)
    h.commit(None)

REMOVE = [
    # Preloaded third-party / promo apps
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/BBM.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/BBM_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_BBM_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Wechat.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Wechat_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_Wechat_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/bingtravel.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/bingtravel_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_bingtravel_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/feedback.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/feedback_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_feedback_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/foodanddrink.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/foodanddrink_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_foodanddrink_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/healthandfitness.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/healthandfitness_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_healthandfitness_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Switch2.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Switch2_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_Switch2_001.provxml',
    # Preloaded / Xaps bloat
    'PROGRAMS/CommonFiles/Xaps/bingfinance.xap',
    'PROGRAMS/CommonFiles/Xaps/bingfinance_License.xml',
    'PROGRAMS/CommonFiles/Xaps/bingnews.xap',
    'PROGRAMS/CommonFiles/Xaps/bingnews_License.xml',
    'PROGRAMS/CommonFiles/Xaps/bingsports.xap',
    'PROGRAMS/CommonFiles/Xaps/bingsports_License.xml',
    'PROGRAMS/CommonFiles/Xaps/bingweather.xap',
    'PROGRAMS/CommonFiles/Xaps/bingweather_License.xml',
    'PROGRAMS/CommonFiles/Xaps/care.xap',
    'PROGRAMS/CommonFiles/Xaps/care_License.xml',
    'PROGRAMS/CommonFiles/Xaps/devicehubspiderman.xap',
    'PROGRAMS/CommonFiles/Xaps/devicehubspiderman_License.xml',
    'PROGRAMS/CommonFiles/Xaps/FacebookWPB.xap',
    'PROGRAMS/CommonFiles/Xaps/FacebookWPB_License.xml',
    'PROGRAMS/CommonFiles/Xaps/GameHub.xap',
    'PROGRAMS/CommonFiles/Xaps/GameHub_License.xml',
    'PROGRAMS/CommonFiles/Xaps/LINE.xap',
    'PROGRAMS/CommonFiles/Xaps/LINE_License.xml',
    'PROGRAMS/CommonFiles/Xaps/mixradio.xap',
    'PROGRAMS/CommonFiles/Xaps/mixradio_License.xml',
    # Provisioning XMLs for removed apps
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_bingfinance_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_bingnews_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_bingsports_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_bingweather_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_care_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_devicehubspiderman_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_GameHub_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_LINE_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_mixradio_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/OEM/mpap_FacebookWPB_003.provxml',
    # Update-migration descriptors for removed apps
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_bingfinance_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_bingnews_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_bingsports_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_bingweather_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_care_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_devicehubspiderman_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_GameHub_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_LINE_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_mixradio_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONEROEM/provxml/mxipupdate_FacebookWPB_003.provxml',
]

def remove_files():
    print('Files:')
    removed = 0
    missing = []
    for rel in REMOVE:
        p = os.path.join(MOUNT, rel)
        if os.path.exists(p):
            os.remove(p)
            removed += 1
        else:
            missing.append(rel)
    print(f'  removed={removed} missing={len(missing)}')
    for m in missing:
        print('  MISSING:', m)

if __name__ == '__main__':
    apply_software()
    apply_system()
    apply_default()
    remove_files()
    print('DONE')
