# FerOS WinPhone 8.1 — сертификаты для HTTPS

Статус: **проверено на Lumia 535 (RM-1090)**: после установки набора перестали появляться предупреждения о сертификате на GitHub и Яндексе (`ya.ru`, `mail.yandex.ru`).

## Зачем это нужно

В Windows Phone 8.1 встроенное хранилище корневых сертификатов устарело (база 2014 года). Современные сайты перешли на новые корневые и промежуточные сертификаты:

- Let's Encrypt, DigiCert, Google Trust Services, Amazon, SSL.com;
- Sectigo / USERTrust (например, GitHub);
- GlobalSign E46 / R46 (например, Яндекс);
- HARICA (например, `dzen.ru`, куда Яндекс может перенаправлять).

IE на WP8.1 начинает показывать «проблему с сертификатом безопасности сайта», даже если сам сайт и TLS-соединение работают. Установка современных корневых и промежуточных сертификатов убирает эти предупреждения.

> Сертификаты исправляют только доверие к HTTPS-сертификатам. Старый движок IE11 они не обновляют: современные JS/CSS и часть сайтов всё равно могут работать некорректно.

## Состав набора

В папке `certs/` лежат **21 сертификат** (18 корневых и 3 промежуточных). Все это публичные сертификаты центров сертификации, без приватных ключей.

| № | Файл | Сертификат | Тип | Для чего |
|---|------|------------|-----|----------|
| 1 | `isrgrootx1.cer` | ISRG Root X1 (Let's Encrypt) | Root | Сайты Let's Encrypt (RSA) |
| 2 | `isrgrootx2.cer` | ISRG Root X2 (Let's Encrypt) | Root | Сайты Let's Encrypt (ECDSA) |
| 3 | `DigiCertGlobalRootG2.cer` | DigiCert Global Root G2 | Root | Сайты DigiCert |
| 4 | `DigiCertGlobalRootG3.cer` | DigiCert Global Root G3 | Root | Сайты DigiCert (ECDSA) |
| 5 | `gtsr1.cer` | GTS Root R1 (Google Trust Services) | Root | Сайты Google Trust Services |
| 6 | `gtsr2.cer` | GTS Root R2 (Google Trust Services) | Root | Резервная цепочка Google Trust Services |
| 7 | `AmazonRootCA1.cer` | Amazon Root CA 1 | Root | Amazon / CloudFront |
| 8 | `root-r3.cer` | GlobalSign Root CA - R3 | Root | Старая кросс-подпись GlobalSign |
| 9 | `SectigoPublicServerAuthenticationRootE46.cer` | Sectigo Public Server Authentication Root E46 | Root | GitHub и другие сайты Sectigo (ECDSA) |
| 10 | `SectigoPublicServerAuthenticationRootR46.cer` | Sectigo Public Server Authentication Root R46 | Root | GitHub и другие сайты Sectigo (RSA) |
| 11 | `USERTrustECCCertificationAuthority.cer` | USERTrust ECC Certification Authority | Root | Кросс-подпись Sectigo E46 |
| 12 | `USERTrustRSACertificationAuthority.cer` | USERTrust RSA Certification Authority | Root | Кросс-подпись Sectigo R46 |
| 13 | `SSLcomTLSECCRootCA2022.cer` | SSL.com TLS ECC Root CA 2022 | Root | Сайты SSL.com (ECDSA) |
| 14 | `SSLcomTLSRSARootCA2022.cer` | SSL.com TLS RSA Root CA 2022 | Root | Сайты SSL.com (RSA) |
| 15 | `GlobalSignRootE46.cer` | GlobalSign Root E46 | Root | Яндекс: `yandex.ru`, `ya.ru`, `id.yandex.ru` |
| 16 | `GlobalSignRootR46.cer` | GlobalSign Root R46 | Root | Яндекс: `mail.yandex.ru`, `passport.yandex.ru` |
| 17 | `GlobalSignGCCE46OVTLSCA2025.cer` | GlobalSign GCC E46 OV TLS CA 2025 | Intermediate | ECDSA-цепочка Яндекса |
| 18 | `GlobalSignGCCR46OVTLSCA2025.cer` | GlobalSign GCC R46 OV TLS CA 2025 | Intermediate | RSA-цепочка Яндекса |
| 19 | `HARICATLSECCRootCA2021.cer` | HARICA TLS ECC Root CA 2021 | Root | `dzen.ru` и другие сайты HARICA |
| 20 | `HellenicECCRootCA2015.cer` | Hellenic Academic and Research Institutions ECC RootCA 2015 | Root | Кросс-подпись HARICA 2021 |
| 21 | `HARICADVTLSSECIntermediate.cer` | HARICA DV TLS ECC | Intermediate | Промежуточный для `dzen.ru` |

Часть сертификатов (1–7, 13–14) добавлена с запасом, чтобы реже ловить предупреждения на других современных сайтах.

## Установка на Lumia 535

Понадобятся ПК и Lumia в одной Wi‑Fi сети.

1. На ПК из корня репозитория запустите:

   ```powershell
   python tools\serve_certs.py
   ```

   Скрипт поднимет HTTP-сервер на порту `8088` и напечатает один или несколько адресов. Выберите адрес вашей локальной/Wi‑Fi сети (обычно `192.168.x.x`); адреса WSL, Radmin VPN и т.п. не подойдут.

   Если Windows запросит доступ в брандмауэре — разрешите для частных сетей.

2. На Lumia подключитесь к той же Wi‑Fi сети и откройте **Internet Explorer**.

3. Введите адрес из шага 1, например:

   ```text
   http://192.168.x.x:8088/
   ```

4. На странице нажимайте сертификаты **по порядку, с 1 по 21**. Для каждого:

   - нажмите на кнопку сертификата;
   - откройте скачанный `.cer` (IE может запросить его дважды — это нормально);
   - нажмите **«Установить» / «Install»** и подтвердите.

5. После установки всех 21 сертификата сервер на ПК можно остановить (`Ctrl+C`). Перезагружать телефон не нужно.

6. Проверьте в IE:

   - `https://github.com`
   - `https://ya.ru`
   - `https://mail.yandex.ru`
   - `https://dzen.ru`

## Важно

- После **сброса телефона к заводским настройкам** или перепрошивки установленные пользователем сертификаты удаляются — установите набор заново.
- Сертификаты устанавливаются только через IE по HTTP-странице с ПК; без рабочего Проводника на телефоне это самый простой способ.
- Если сайт всё равно показывает предупреждение, посмотрите точный текст ошибки (в предупреждении — «Подробнее» / «Дополнительные сведения»): может понадобиться ещё один корень/промежуточный сертификат конкретного сайта.
- `https://www.google.com` может быть недоступен по причинам сети/блокировок или из-за старого IE — сертификаты это не исправляют.

## Файлы

- `certs/` — 21 файл `.cer`, страница `certs/index.html` и контрольные суммы `certs/SHA256SUMS.txt`
- `tools/serve_certs.py` — локальный HTTP-сервер с правильным MIME-типом для `.cer`
