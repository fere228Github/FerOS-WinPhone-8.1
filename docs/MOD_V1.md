# FerOS WinPhone 8.1 — мод v1 (MainOS, RM-1090)

Статус: **прошито на Lumia 535 (RM-1090) и проверено — система загружается, всё работает.** Windows определяет устройство как `FerOS WinPhone 8.1`.

## Базовая прошивка

- Устройство: Microsoft Lumia 535 Dual SIM (RM-1090)
- Product Code: `059W6D9` (RM-1090 VAR EURO 6A CV)
- Файл: `RM1090_02074.00000.15234.28006_RETAIL_prod_signed_1010_026120_000-BY_MV.ffu`
- Версия ОС: `8.10.14234.375`
- Размер: `1 832 386 560` байт
- MD5: `f936fc8a877cff8a7ff450b435ad0e92`
- Источник: Internet Archive (`lumiadb2`)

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
- Аппаратные идентификаторы (`PhoneManufacturer`, `PhoneHardwareVariant`, `PhoneManufacturerModelName` = `RM-1090_1010`) оставлены без изменений для совместимости.

### 3. Деблоат

Для RM-1090 удалено **39 файлов** (в этой EURO-сборке отсутствовали 22 файла из общего списка RM-1092, в PKG-варианте их не было):
- Facebook, Bing Finance / News / Sports / Weather / Travel
- Food & Drink, Health & Fitness
- Feedback (приложение)
- Switch2, devicehubspiderman

Системные приложения (камера, FileManager, VCLibs, PlayReady, настройки экрана/звука/сети, Regulatory и др.) оставлены.

## Технический путь

1. `WPinternals.exe -DumpFFU <ffu> <dir> MainOS` — извлечение раздела MainOS (NTFS).
2. WSL Debian + `ntfs-3g`: образ смонтирован read-write.
3. `hivex` (Python): правки реестра (`SOFTWARE`, `SYSTEM`, `DEFAULT`).
4. Удаление файлов пакетов/провижининга из NTFS-образа.
5. Проверка: `ntfsfix -n`, чтение реестра, SHA-256.

## Артефакты (в рабочей папке, не в git)

- `work/FerOS-v1-rm1090/MainOS.bin` — модифицированный раздел RM-1090
- SHA-256: `3D6CC840EA7403BE2D4AFE8FE80B44B172B0981E3F7128284CBCFD2A1769C1FA`
- `work/FerOS-v1-rm1090/FerOS-WinPhone-8.1-v1-RM1090.zip` — Custom ROM ZIP для WPinternals

## Следующие шаги

1. Сделать бэкап телефона (обязательно).
2. Прошить Custom ROM ZIP через `WPinternals -FlashCustomROM`.
3. Проверить загрузку/работу.
