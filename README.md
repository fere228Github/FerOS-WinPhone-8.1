# FerOS WinPhone 8.1

Экспериментальная система на базе Windows Phone 8.1.  
Цель проекта — анонимность, чистота системы и функциональность.

> Проект не является новой ОС с нуля. Это кастомная модификация официальной прошивки Windows Phone 8.1 для **Microsoft Lumia 535 Dual SIM (RM-1090)**.

## Статус

- **FerOS v1** — прошита и проверена на Lumia 535 (RM-1090), система загружается и работает.
- **FerOS v2** — прошита и проверена: дополнительный деблоат и оптимизация служб.
- **HTTPS-сертификаты** — набор современных корневых/промежуточных сертификатов установлен и проверен: GitHub и Яндекс открываются без предупреждений.
- **Boot-логотип** — первый экран загрузки заменён на FerOS (`PLAT\logo1.png`); второй синий экран Windows пока не заменён, подробности в [docs/BOOT_LOGO.md](docs/BOOT_LOGO.md).
- Брендинг: Windows определяет устройство как **FerOS WinPhone 8.1**.

## Целевое устройство

- Устройство: **Microsoft Lumia 535 Dual SIM (RM-1090)**
- Product Code: **059W6D9** (`RM-1090 VAR EURO 6A CV`)
- Базовая ОС: **8.10.14234.375**
- Базовая FFU: `RM1090_02074.00000.15234.28006_RETAIL_prod_signed_1010_026120_000-BY_MV.ffu`
- MD5 базовой FFU: `f936fc8a877cff8a7ff450b435ad0e92`

> ⚠️ Не прошивайте этот образ на другие модели/варианты Lumia — только RM-1090 с указанной базой.

## Что изменено

### v1

- Телеметрия отключена: `AllowTelemetry = 0`, отчёты/автозагрузка обновлений отключены.
- Отключены `DataCollection`, `DiagnosticSvc`, `FeedbackSvc`, `telrepsvc`.
- Запрещён рекламный ID.
- Настройки Nokia Analytics/Feedback отключены.
- Брендинг: `FerOS WinPhone 8.1` / `FerOS`.
- Удалён первый пакет предустановленного bloatware.

### v2

- Удалены ещё 52 файла: `GameHub`, `care`, `Messenger`, `selfie`, `Yandex`, `cinemagraph`, `creativestudio`, `GamesHub.Retail`, `LitRes`, `OneDriveWPB`, `SkypeStub`, `storyteller`, `Vkontakte`, `Yandex.Music`.
- Отключены службы: `DiagTrack`, `dcpsvc`, `DuSvc`, `UpdateMgrSvc`, `bmrsvc`, `bmr2monitorsvc`, `NcsdPluginSvc`.
- `CGSvc` переведена в manual.
- Подробности: [docs/MOD_V1.md](docs/MOD_V1.md), [docs/MOD_V2.md](docs/MOD_V2.md), [docs/FFU_ANALYSIS.md](docs/FFU_ANALYSIS.md).

## Важно перед началом

- Прошивка и разблокировка выполняются **на свой риск**.
- Обязательно сделайте **полный бэкап** разделов `EFIESP`, `MainOS`, `Data`.
- Не форматируйте разделы телефона, если Windows предложит это сделать в Mass Storage Mode.
- Бэкап и оригинальная FFU сохраняются локально, они не входят в git из-за размера.
- Встроенный Windows Update в FerOS отключён.

## Инструкция по прошивке

### 1. Подготовка

Понадобятся:
- Lumia 535 Dual SIM (RM-1090), заряженная батарея (>50%), USB-кабель с передачей данных;
- **Windows Phone Internals 2.9.2**: https://github.com/ReneLergner/WPinternals/releases
- оригинальная FFU RM-1090 (см. выше);
- для разблокировки загрузчика Lumia 535 — **Lumia535Utils**: https://github.com/sonic011gamer/Lumia535Utils

### 2. Разблокировка загрузчика (Lumia 535)

Стандартный анлок WPinternals для Lumia 535 не срабатывает. Используется Lumia535Utils:

1. Скачайте из релиза Lumia535Utils:
   - `EFIESP.dev.menu.only.bin`
   - `Unlock.535.zip` (внутри `Unlock.bat`)
2. В WPinternals откройте раздел **Flash** и прошейте отдельный раздел **EFIESP** файлом `EFIESP.dev.menu.only.bin`.
3. После перезагрузки удерживайте **Vol−** до появления **Developer Menu**.
4. Выберите **USB Mass Storage**.
5. Запустите `Unlock.bat` из `Unlock.535.zip` (телефон должен быть в Mass Storage Mode).
6. Дождитесь сообщения `Phone is unlocked!`.

### 3. Бэкап

1. Откройте WPinternals → **Backup**.
2. Укажите архив, например `Lumia535-RM1090-Backup.zip`.
3. Нажмите **Backup phone** и дождитесь завершения.

В архиве должны быть `EFIESP.bin`, `MainOS.bin`, `Data.bin`.

### 4. Прошивка FerOS

1. Перезагрузите телефон в обычный режим (не удерживая Vol−).
2. Подключите к ПК и убедитесь, что Windows видит устройство.
3. Запустите WPinternals от имени администратора.
4. Откройте **Flash → Flash Custom ROM**.
5. Выберите `FerOS-WinPhone-8.1-v2-RM1090.zip`.
6. Нажмите **Flash custom ROM** и дождитесь окончания записи и перезагрузки.

### 5. После прошивки

Мы прошиваем только `MainOS`, поэтому старые приложения и ярлыки могут остаться в разделе `Data` (и не запускаться, если их XAP удалён).

Для чистой FerOS:
- **Настройки → О телефоне → Сброс телефона** (сброс к заводским настройкам).
- После сброса телефон загрузится с чистой FerOS v2; брендинг и отключённые службы сохранятся.

### 6. Сертификаты для HTTPS

После сброса/перепрошивки встроенное хранилище сертификатов WP8.1 остаётся старым, поэтому для GitHub, Яндекса и других современных сайтов набор сертификатов нужно установить заново:

1. На ПК из корня репозитория запустите `python tools\serve_certs.py`.
2. На Lumia в той же Wi‑Fi сети откройте в IE адрес вида `http://<IP_ПК>:8088/`.
3. Установите сертификаты **1–21** по порядку.

Подробный список и инструкция: [docs/CERTIFICATES.md](docs/CERTIFICATES.md).

## Восстановление

- **Из бэкапа:** в WPinternals используйте восстановление/прошивку архива `Lumia535-RM1090-Backup.zip` (в нём `EFIESP.bin`, `MainOS.bin`, `Data.bin`).
- **Из официальной FFU:** прошейте оригинальную `RM1090_..._BY_MV.ffu` через WPinternals (полный сброс).

## Сборка модов

В репозитории лежат скрипты:

- `tools/feros_mod_v1.py` — правки реестра/удаление приложений v1.
- `tools/feros_mod_v2.py` — дополнительный деблоат и отключение служб v2.
- `tools/verify_mod_v1.py`, `tools/verify_mod_v2.py` — проверка изменений.

Общий процесс:
1. `WPinternals.exe -DumpFFU <FFU> <dir> MainOS` — извлечь `MainOS.bin`.
2. Смонтировать образ NTFS (в WSL через `ntfs-3g`).
3. Применить нужный скрипт (через `hivex` для реестра и удаление файлов).
4. Размонтировать, проверить `ntfsfix -n`.
5. Упаковать `MainOS.bin` в ZIP для `WPinternals -FlashCustomROM`.

## Ограничения

- Это **Windows Phone 8.1** внутри; заменить ядро/защищённые компоненты нельзя.
- Полностью убрать слежку на уровне закрытой системы нельзя — отключено максимум доступного через реестр/службы.
- Встроенный Windows Update отключён; автоматических OTA-обновлений FerOS нет. Новые версии FerOS ставятся перепрошивкой через ПК.
- FerOS Updater / замена Windows Update не реализованы.
- Сертификаты устраняют предупреждения HTTPS, но не обновляют движок IE11: часть современных сайтов всё равно может отображаться некорректно.
- Плиточная оболочка Windows Phone сохранена.

## Структура репозитория

- `assets/` — логотипы, шапка и концепты FerOS; `assets/bootlogo/` — boot-логотипы
- `certs/` — 21 сертификат для HTTPS и страница установки `index.html`
- `docs/` — анализ FFU, описание модов v1/v2, инструкция по сертификатам, заметки по boot-логотипам
- `tools/` — скрипты модификации/проверки, `serve_certs.py`, генерация boot-логотипов
- `update/version.json` — заготовка манифеста версии

Локальные артефакты (не в git, папка `work/`):
- `work/stock/` — оригинальная FFU и emergency-файлы
- `work/backup/` — бэкап телефона
- `work/FerOS-v2-rm1090/` — модифицированный `MainOS.bin` и Custom ROM ZIP

## Благодарности

- ReneLergner / WPinternals
- sonic011gamer / Lumia535Utils
- lumiadb / Internet Archive — сохранённые FFU
- сообществу Windows Phone
