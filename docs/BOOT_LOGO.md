# FerOS WinPhone 8.1 — boot-логотипы (Lumia 535, RM-1090)

## Текущий статус

- **Первый экран загрузки — FerOS**: заменён `PLAT\logo1.png` (540×960, RGB PNG) и прошит в раздел `PLAT`. Работает, проверено на Lumia 535.
- **Второй экран — синий Windows**: пока не заменён. Штатный `PLAT\logo2.bmp` на WP8.1 не влияет на этот экран; попытка заменить `bootres.dll` в `MainOS` тоже не дала видимого результата (см. ниже).
- Текущий `MainOS` на телефоне — **FerOS v2** (без экспериментальных правок boot-логотипа).

## Файлы

- `assets/bootlogo/logo1.png` — первый экран (FerOS + `WinPhone 8.1`, 540×960, RGB PNG)
- `assets/bootlogo/logo2.bmp` — второй экран для `PLAT\logo2.bmp` (540×960, 8-bit BMP, формат/заголовок как у штатного файла)
- `assets/bootlogo/FerOSBoot.bmp` — 24-bit BMP 540×960 для OEM-override (`WPBootScreenOverride`)
- `assets/bootlogo/preview.png` — превью обоих экранов
- `tools/make_bootlogos.py` — генерация логотипов из `assets/feros-logo-win10-style-transparent.png`
- `tools/feros_mod_bootlogo.py` — добавление `FerOSBoot.bmp` и ключа `WPBootScreenOverride` в смонтированный `MainOS` (WSL + `python3-hivex`)

## Как заменён первый экран (PLAT)

Штатный `PLAT.bin` извлекается из FFU:

```powershell
WPinternals.exe -DumpFFU <stock.ffu> work\plat-dump PLAT
```

В корне FAT12-раздела `PLAT` лежат `logo1.png` и `logo2.bmp` (разрешение 540×960). Заменяются через `mcopy` (WSL, пакет `mtools`):

```bash
mcopy -o -i PLAT-FerOS.bin logo1.png ::logo1.png
mcopy -o -i PLAT-FerOS.bin logo2.bmp ::logo2.bmp
```

Прошивка только раздела `PLAT` (размер 8 МБ, `0x29000–0x2CFFF`):

```powershell
WPinternals.exe -FlashPartition PLAT work\plat-bootlogo\PLAT-FerOS.bin
```

Оригинальный `PLAT.bin` сохраняется в `work\plat-dump\PLAT.bin` (откат — той же командой).

## Что выяснено про второй экран

1. **`PLAT\logo2.bmp`** — штатно содержит синий знак Windows, но после замены на жёлтый FerOS-знак второй экран не изменился. На WP8.1 этот файл, судя по всему, не используется для второго экрана (в отличие от Windows 10 Mobile).
2. **`HKLM\SYSTEM\Shell\OEM\BootScreens\WPBootScreenOverride`** (`REG_SZ` = путь к BMP, например `\Windows\System32\FerOSBoot.bmp`) — механизм OEM/операторского boot screen, а не синего логотипа Windows Phone. Ключ был добавлен в `MainOS` v3, но второй экран остался синим.
3. **`MainOS\Windows\Boot\Resources\bootres.dll`** — содержит PE-ресурс `RCDATA,1,1033` (WIM `Boot Resource WIM` с `winlogo1.bmp`, `winlogo2.bmp`, `winlogo3.bmp`, `winlogo3n.bmp`, `winlogo4.bmp`, `winlogo5.bmp`). В v4 все шесть `winlogo*.bmp` были заменены на жёлтый FerOS-знак (24-bit BMP, исходные размеры), WIM пересобран `wimlib-imagex` (`LZX:15`, `--boot`) и внедрён через ResourceHacker. После прошивки v4 второй экран всё равно остался синим — вероятно, загрузчик проверяет подпись `bootres.dll` и использует стандартный логотип, либо логотип берётся не из этого файла. Требует дальнейшего исследования (подпись/тест-режим).

## Если обычный USB-режим не определяется

На текущем ПК Lumia в обычном режиме не появляется (только зарядка), но загрузчик и Mass Storage работают. Прошивать можно через перехват `Lumia BootMgr`:

1. Запустить `WPinternals.exe -FlashCustomROM <rom.zip>` (он ждёт телефон).
2. Выключить Lumia, подключить USB и включить обычным образом (без Vol+).
3. WPinternals ловит `Lumia BootMgr`, переводит в Flash mode и прошивает.

Mass Storage доступен через Developer Menu (удерживать **Vol−** при загрузке → USB Mass Storage).
