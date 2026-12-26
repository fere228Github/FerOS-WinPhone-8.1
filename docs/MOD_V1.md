# FerOS WinPhone 8.1 — мод v1 (MainOS)

Статус: **образ MainOS модифицирован и проверен, на телефон ещё не прошивался.**

## Что изменено в образе MainOS

### 1. Приватность и телеметрия (реестр)

`SOFTWARE`:
- `Microsoft\PolicyManager\current\System\AllowTelemetry` = `0`
- `Microsoft\PolicyManager\default\System\AllowTelemetry\Value` = `0`
- `OEM\Nokia\Analytics\ConsentStatus` = `0`
- `OEM\Nokia\Feedback\UiConfig` = `0`
- `OEM\Nokia\NokiaSvcHost\Plugins\FeedbackSvc\FeedbackSvc\Enabled` = `0`
- `Policies\Microsoft\Windows\AdvertisingInfo\DisabledByGroupPolicy` = `1`
- `Microsoft\Windows\CurrentVersion\AdvertisingInfo\Enabled` = `0`
- `Policies\Microsoft\SQMClient\Windows\CEIPEnable` = `0`
- `Policies\Microsoft\SQMClient\windowsphone\CEIPEnable` = `0`
- `Microsoft\Windows\CurrentVersion\DeviceUpdate\Agent\Client`:
  - `AutoDownload` = `0`
  - `AutoScan` = `0`
  - `ScheduledUpdateEnabled` = `0`
- `Microsoft\Windows\CurrentVersion\DeviceUpdate\Agent\Reporting`:
  - `DisableReporting` = `1`
  - `DisableMOReports` = `1`
  - `DisableUpload` = `1`

`SYSTEM` (службы переведены в disabled, Start=4):
- `DataCollection`
- `DiagnosticSvc`
- `FeedbackSvc`
- `telrepsvc`

`DEFAULT`:
- `Software\Microsoft\Internet Explorer\Geolocation\BlockAllWebsites` = `1`

### 2. Брендинг (только отображаемые строки)

`SYSTEM\Platform\DeviceTargetingInfo`:
- `PhoneFriendlyName` = `FerOS WinPhone 8.1`
- `PhoneManufacturerDisplayName` = `FerOS`
- `PhoneModelName` = `FerOS WinPhone 8.1`
- `PhoneOEMSupportLink` = `https://github.com/fere228Github/FerOS-WinPhone-8.1`
- Аппаратные идентификаторы (`PhoneManufacturer`, `PhoneHardwareVariant`, `PhoneManufacturerModelName`) оставлены без изменений для совместимости.

### 3. Деблоат (удалено 61 файл из MainOS)

Удалены пакеты и связанные с ними лицензии/провижининг/миграционные описания:
- WeChat, BBM, LINE, Facebook, GameHub
- mixradio, care, devicehubspiderman
- Bing Finance / News / Sports / Weather / Travel
- Food & Drink, Health & Fitness
- Feedback (приложение)
- Switch2 (миграция)

Системные приложения (камера, FileManager, VCLibs, PlayReady, настройки экрана/звука/сети, Regulatory и др.) оставлены.

## Технический путь

1. `WPinternals.exe -DumpFFU <ffu> <dir> MainOS` — извлечение раздела MainOS (NTFS).
2. WSL Debian + `ntfs-3g`: образ смонтирован read-write.
3. `hivex` (Python): правки реестра (`SOFTWARE`, `SYSTEM`, `DEFAULT`).
4. Удаление файлов пакетов/провижининга из NTFS-образа.
5. Проверка: `ntfsfix -n`, чтение реестра, листинг 7-Zip.

## Артефакты (в рабочей папке, не в git)

- `work/FerOS-v1/MainOS.bin` — модифицированный раздел
- SHA-256: `F3C6D898A3708BBDC526FA5A583B2061BBBE008DFF167033EB96D519E63F268A`

## Следующие шаги

1. Сделать бэкап телефона (обязательно).
2. Подготовить Custom ROM ZIP для `WPinternals -FlashCustomROM`.
3. Прошить на Lumia 535 и проверить загрузку/работу.
