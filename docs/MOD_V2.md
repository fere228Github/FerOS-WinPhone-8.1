# FerOS WinPhone 8.1 — мод v2 (деблоат и оптимизация, RM-1090)

Статус: **прошито на Lumia 535 (RM-1090), система загружается и работает.**

База: FerOS v1 для RM-1090 (`059W6D9`, OS `8.10.14234.375`).

## Что изменено в v2

### 1. Дополнительный деблоат (удалено 52 файла)

Удалены оставшиеся приложения и связанные лицензии/провижининг/миграционные описания:

- Preloaded: `care`, `GameHub`, `Messenger`, `selfie`, `Yandex`
- Xaps: `cinemagraph`, `creativestudio`, `GamesHub.Retail`, `LitRes`, `OneDriveWPB`, `SkypeStub`, `storyteller`, `Vkontakte`, `Yandex.Music`

Оставлены системные/полезные приложения: `nokiacamera`, `audio`, `displaysettings`, `touchsettings`, `networkplus`, `FileManager`, `VCLibs`, `PlayReady`, `Calendar`, `Podcast`, `XboxMusic`, `XboxVideo`, `regulatory` и др.

### 2. Дополнительная оптимизация служб (SYSTEM)

Переведены в disabled (`Start = 4`):
- `DiagTrack` (телеметрия/диагностика)
- `dcpsvc` (DataCollectionPublishingService)
- `DuSvc` (Device Update Service)
- `UpdateMgrSvc` (Windows Phone Update Manager)
- `bmrsvc` (Windows Phone Backup Restore Service)
- `bmr2monitorsvc` (setting sync / monitor)
- `NcsdPluginSvc` (Nokia Care Service)

Переведена в manual (`Start = 3`):
- `CGSvc` (Cortana Grammar Service)

Ранее отключённые в v1 службы (`DataCollection`, `DiagnosticSvc`, `FeedbackSvc`, `telrepsvc`) остаются отключёнными.

## Артефакты (в рабочей папке, не в git)

- `work/FerOS-v2-rm1090/MainOS.bin`
- SHA-256: `3400196F2F5E2FA2B6C2B25A99B2BD1F59CA5108B8E794DE9ABD5596076B1191`
- `work/FerOS-v2-rm1090/FerOS-WinPhone-8.1-v2-RM1090.zip` — Custom ROM ZIP для WPinternals

## Следующие шаги

1. Прошить v2 через WPinternals (`-FlashCustomROM`) на Lumia 535.
2. Проверить загрузку и работу системы.
3. При необходимости восстановить v1/бэкап.
