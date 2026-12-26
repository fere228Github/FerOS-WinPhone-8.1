import hivex, struct, os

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

def get_node(h, path):
    n = h.root()
    for part in path:
        n = child(h, n, part)
        if n is None:
            return None
    return n

def set_dword(h, path, name, value):
    n = get_node(h, path)
    if n is None:
        raise RuntimeError('missing key: ' + '\\'.join(path))
    h.node_set_value(n, {'key': name, 't': 4, 'value': struct.pack('<I', value)})
    print(f'  DWORD {"/".join(path)} :: {name} = {value}')

def apply_services():
    print('SYSTEM services:')
    h = open_hive('SYSTEM', True)
    for cs in ['ControlSet001', 'ControlSet002', 'ControlSet003']:
        if child(h, h.root(), cs) is None:
            continue
        for svc in ['DiagTrack', 'dcpsvc', 'DuSvc', 'UpdateMgrSvc', 'bmrsvc', 'bmr2monitorsvc', 'NcsdPluginSvc']:
            n = get_node(h, [cs, 'Services', svc])
            if n is not None:
                set_dword(h, [cs, 'Services', svc], 'Start', 4)
            else:
                print('  (missing service)', svc)
        if get_node(h, [cs, 'Services', 'CGSvc']) is not None:
            set_dword(h, [cs, 'Services', 'CGSvc'], 'Start', 3)
    h.commit(None)

REMOVE = [
    # Preloaded bloat remaining after v1
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/care.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/care_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_care_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/GameHub.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/GameHub_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_GameHub_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Messenger.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Messenger_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_Messenger_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/selfie.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/selfie_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_selfie_001.provxml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Yandex.xap',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/Yandex_License.xml',
    'PROGRAMS/CommonFiles/OEM/Public/PreloadedApps/tier3Apps/MPAP_Yandex_001.provxml',
    # Xaps bloat
    'PROGRAMS/CommonFiles/Xaps/cinemagraph.xap',
    'PROGRAMS/CommonFiles/Xaps/cinemagraph_License.xml',
    'PROGRAMS/CommonFiles/Xaps/creativestudio.xap',
    'PROGRAMS/CommonFiles/Xaps/creativestudio_License.xml',
    'PROGRAMS/CommonFiles/Xaps/GamesHub.Retail.xap',
    'PROGRAMS/CommonFiles/Xaps/GamesHub.Retail_License.xml',
    'PROGRAMS/CommonFiles/Xaps/LitRes.xap',
    'PROGRAMS/CommonFiles/Xaps/LitRes_License.xml',
    'PROGRAMS/CommonFiles/Xaps/OneDriveWPB.xap',
    'PROGRAMS/CommonFiles/Xaps/OneDriveWPB_License.xml',
    'PROGRAMS/CommonFiles/Xaps/SkypeStub.xap',
    'PROGRAMS/CommonFiles/Xaps/SkypeStub_License.xml',
    'PROGRAMS/CommonFiles/Xaps/storyteller.xap',
    'PROGRAMS/CommonFiles/Xaps/storyteller_License.xml',
    'PROGRAMS/CommonFiles/Xaps/Vkontakte.xap',
    'PROGRAMS/CommonFiles/Xaps/Vkontakte_License.xml',
    'PROGRAMS/CommonFiles/Xaps/Yandex.Music.xap',
    'PROGRAMS/CommonFiles/Xaps/Yandex.Music_License.xml',
    # Provisioning XMLs
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_cinemagraph_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_creativestudio_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_LitRes_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_SkypeStub_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_storyteller_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_Vkontakte_001.provxml',
    'PROGRAMS/CommonFiles/Provisioning/Microsoft/MPAP_Yandex.Music_001.provxml',
    'Windows/system32/Provisioning/Microsoft/MPAP_GamesHub_001.provxml',
    'Windows/system32/Provisioning/Microsoft/mpap_OneDriveWPB_005.provxml',
    # Migration descriptors
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_cinemagraph_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_creativestudio_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_LitRes_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_OneDriveWPB_005.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_SkypeStub_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_storyteller_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_UninstallSplashGamesHub_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_Vkontakte_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdate_Yandex.Music_001.provxml',
    'PROGRAMS/DUMIGRATIONPROVISIONERMICROSOFT/provxml/mxipupdateearly_GamesHub_001.provxml',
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
    apply_services()
    remove_files()
    print('DONE_V2')
