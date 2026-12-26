# Анализ FFU (Lumia 535 / RM-1092)

## Исходные данные

- Устройство: Microsoft Lumia 535 Dual SIM (RM-1092)
- Прошивка: `RM1092_02074.00000.15234.28008_RETAIL_prod_signed_1002_0260F9_000-TH.ffu`
- Версия ОС: `8.10.14234.375`
- Инструмент: Windows Phone Internals 2.9.2 (CLI `-DumpFFU`)

## Что уже сделано

- Извлечён основной системный раздел **MainOS** (`MainOS.bin`, ~2.5 ГБ).
- Файловая система: **NTFS 3.1**.
- Получен список файлов раздела (~17 000 записей).
- Извлечены и просмотрены все пакеты приложений (41 пакет: `.xap` / `.appx`).

## Найденные пакеты приложений

### Кандидаты на удаление (деблоат / сторонние / промо)

- `Wechat.xap` (~25 МБ)
- `BBM.xap` (~13.5 МБ)
- `LINE.xap` (~17 МБ)
- `FacebookWPB.xap` (~9 МБ)
- `GameHub.xap` (~44 МБ)
- `mixradio.xap` (~8 МБ)
- `devicehubspiderman.xap` (~5 МБ)
- `care.xap` (~4 МБ)
- `foodanddrink.xap` (~6.5 МБ)
- `healthandfitness.xap` (~9 МБ)
- `bingtravel.xap`, `bingfinance.xap`, `bingnews.xap`, `bingsports.xap`
- `Switch2.xap` (миграция)

### Приватность

- `feedback.xap` — убрать (Feedback / отзывы)
- `MPAP_feedback_001.provxml` — проверить и убрать провижининг feedback

### Опционально (по желанию)

- `OneDriveWPB.xap`, `SkypeStub.xap`
- `XboxMusic.Retail.xap`, `XboxVideo.Retail.xap`, `GamesHub.Retail.xap`
- `bingweather.xap`
- `selfie.xap`, `storyteller.xap` (если не нужны)

### Оставить (системные / настройки оборудования)

- `AppPlat.Apps.FileManager.Retail.appx`
- `Microsoft.VCLibs.12.00.Phone.appx`
- `Microsoft.Media.PlayReadyClient.appx`
- `BatterySenseStore_arm.appx`
- `Exp.Apps.Calendar.Retail.appx`, `Exp.Apps.Podcast.Retail.appx`
- `displaysettings.xap`, `touchsettings.xap`, `audio.xap`, `networkplus.xap`
- `regulatory.xap`, `IETileManager_Retail.xap`
- `nokiacamera.xap` (камера — нужна для работы устройства)

> Часть файлов с хеш-именами (`58b2...xap`, `7e6c...xap`, `f117...xap`) требует дополнительной идентификации перед удалением.

## Следующие шаги

1. Изучить реестр и провижининг в MainOS (телеметрия, рекламный ID, фоновые задачи).
2. Извлечь остальные разделы FFU (EFIESP и др.) при необходимости.
3. Определить способ сборки мода:
   - живой мод на телефоне (проще, безопаснее);
   - модификация MainOS + прошивка раздела (сложнее, нужен бэкап).
4. Сделать бэкап и протестировать первый FerOS-мод.
