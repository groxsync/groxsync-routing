<div align="center">

<table width="100%">
<tr>
<td align="center"><a href="https://github.com/groxsync/groxsync-geoip">GROXSYNC GeoIP</a></td>
<td align="center"><a href="https://github.com/groxsync/groxsync-geosite">GROXSYNC Geosite</a></td>
<td align="center"><a href="https://github.com/groxsync/groxsync-routing"><b>🚀 GROXSYNC Routing</b></a></td>
</tr>
<tr>
<td align="center"><img src="https://img.shields.io/github/downloads/groxsync/groxsync-geoip/total.svg" alt="Downloads"> <img src="https://data.jsdelivr.com/v1/package/gh/groxsync/groxsync-geoip/badge" alt="jsDelivr"></td>
<td align="center"><img src="https://img.shields.io/github/downloads/groxsync/groxsync-geosite/total.svg" alt="Downloads"> <img src="https://data.jsdelivr.com/v1/package/gh/groxsync/groxsync-geosite/badge" alt="jsDelivr"></td>
<td align="center"><img src="https://img.shields.io/github/stars/groxsync/groxsync-routing.svg" alt="Stars"> <img src="https://img.shields.io/badge/Happ-blue.svg" alt="Happ"> <img src="https://img.shields.io/badge/Mihomo-grey.svg" alt="Mihomo"> <img src="https://img.shields.io/badge/Incy-darkgreen.svg" alt="Incy"></td>
</tr>
</table>

# 🚀 GROXSYNC Routing

**Готовые конфигурации маршрутизации для [Happ](https://happ.su), [INCY](https://incy.cc) и [Mihomo](https://github.com/MetaCubeX/mihomo) (Clash Meta, Clash Mi и др.)**

> В Mihomo маршрут игр выбирается в группе «Игры». Сервисы из списка проверки IP подключаются напрямую и видят внешний IP пользователя или его оператора.

**Таргет:** 🇷🇺 Россия + 🇧🇾 Беларусь

</div>

---

## Игры и проверка IP

В профилях DEFAULT, WHITELIST и JSONSUB для Happ и INCY в `DirectSites` входят
`epicgames`, `steam`, `blizzard`, `escapefromtarkov`, `riot`, `faceit`, `origin` и `ip-checkers`.
Обновите и профиль, и базу GeoSite. Для прямого доступа к `abrahamjuliot.github.io`
нужна сборка GeoSite с исключением для GitHub Pages. В DEFAULT остаётся приоритет
блокировок, затем прокси и прямых маршрутов. Если подписка передаёт готовый JSON Xray,
укажите эти же восемь категорий в правилах самой подписки выше общих правил прокси.

В обоих шаблонах Mihomo откройте группу **Игры** и выберите маршрут.

- **🔓 Без VPN (игры)** подключает игры напрямую. Это начальный выбор.
- **🛡️ Через GROXSYNC** следует за выбором в основной группе GROXSYNC.
  Для подключения через VPN выберите там сервер или автовыбор.
  Если в основной группе выбрано «Без VPN», игры также подключатся напрямую.

Выбор сохраняется. В переключатель входят семь игровых категорий, включая FACEIT,
[игровые процессы](MIHOMO/custom-rules/games.yaml), CDN Epic, EA, FirstLook и Pragma.
Правила игр применяются до общих ограничений IPv6 и UDP/443. Блокировки рекламы
и телеметрии остаются выше. Проверки IP из `ip-checkers` идут напрямую при обоих
положениях переключателя. Правило процесса может затронуть и другие приложения,
например использующие `javaw.exe`.

Соединение с неизвестным игровым IP без имени домена и распознанного процесса
обрабатывается общими правилами. Сервисы проверки IP вне списка могут увидеть адрес VPN.

## 📱 Установка для Happ

<table width="100%">
<thead><tr><th align="left">Способ</th><th align="left">Ссылка</th><th align="left">Описание</th></tr></thead>
<tbody>
<tr><td>⚡ Быстрая установка</td><td><a href="https://routing.help">routing.help</a></td><td>Редирект на DEFAULT-диплинк, открыть на устройстве</td></tr>
<tr><td colspan="3"><b>DEFAULT</b> — полный профиль: RU/BY direct, YouTube/Telegram/GitHub через прокси, реклама блокируется</td></tr>
<tr><td>🔗 DEFAULT.DEEPLINK</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/HAPP/DEFAULT.DEEPLINK">Просмотр</a></td><td>Диплинк-ссылка в текстовом формате</td></tr>
<tr><td>📊 DEFAULT.JSON</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/HAPP/DEFAULT.JSON">Просмотр</a></td><td>JSON-конфиг роутинга</td></tr>
<tr><td colspan="3"><b>WHITELIST</b> — напрямую идут белые списки РФ, игры и проверки IP</td></tr>
<tr><td>🔗 WHITELIST.DEEPLINK</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/HAPP/WHITELIST.DEEPLINK">Просмотр</a></td><td>Диплинк-ссылка в текстовом формате</td></tr>
<tr><td>📊 WHITELIST.JSON</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/HAPP/WHITELIST.JSON">Просмотр</a></td><td>JSON-конфиг роутинга</td></tr>
<tr><td colspan="3"><b>JSONSUB</b> — DNS, базы GeoIP и GeoSite, прямой маршрут для игр и проверок IP</td></tr>
<tr><td>🔗 JSONSUB.DEEPLINK</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/HAPP/JSONSUB.DEEPLINK">Просмотр</a></td><td>Диплинк-ссылка в текстовом формате</td></tr>
<tr><td>📊 JSONSUB.JSON</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/HAPP/JSONSUB.JSON">Просмотр</a></td><td>JSON-конфиг роутинга</td></tr>
</tbody>
</table>

## 📱 Установка для INCY

<table width="100%">
<thead><tr><th align="left">Способ</th><th align="left">Ссылка</th><th align="left">Описание</th></tr></thead>
<tbody>
<tr><td>⚡ Быстрая установка</td><td><a href="https://incy.routing.help">incy.routing.help</a></td><td>Редирект на DEFAULT-диплинк, открыть на устройстве</td></tr>
<tr><td colspan="3"><b>DEFAULT</b> — полный профиль: RU/BY direct, YouTube/Telegram/GitHub через прокси, реклама блокируется</td></tr>
<tr><td>🔗 DEFAULT.DEEPLINK</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/INCY/DEFAULT.DEEPLINK">Просмотр</a></td><td>Диплинк-ссылка в текстовом формате</td></tr>
<tr><td>📊 DEFAULT.JSON</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/INCY/DEFAULT.JSON">Просмотр</a></td><td>JSON-конфиг роутинга</td></tr>
<tr><td colspan="3"><b>WHITELIST</b> — напрямую идут белые списки РФ, игры и проверки IP</td></tr>
<tr><td>🔗 WHITELIST.DEEPLINK</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/INCY/WHITELIST.DEEPLINK">Просмотр</a></td><td>Диплинк-ссылка в текстовом формате</td></tr>
<tr><td>📊 WHITELIST.JSON</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/INCY/WHITELIST.JSON">Просмотр</a></td><td>JSON-конфиг роутинга</td></tr>
<tr><td colspan="3"><b>JSONSUB</b> — DNS, базы GeoIP и GeoSite, прямой маршрут для игр и проверок IP</td></tr>
<tr><td>🔗 JSONSUB.DEEPLINK</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/INCY/JSONSUB.DEEPLINK">Просмотр</a></td><td>Диплинк-ссылка в текстовом формате</td></tr>
<tr><td>📊 JSONSUB.JSON</td><td><a href="https://raw.githubusercontent.com/groxsync/groxsync-routing/refs/heads/main/INCY/JSONSUB.JSON">Просмотр</a></td><td>JSON-конфиг роутинга</td></tr>
</tbody>
</table>

## 💻 Установка для Mihomo (Clash Meta)

- Для Remnawave используйте [template_remnawave.yaml](MIHOMO/template_remnawave.yaml).
  Панель заполняет список узлов и группы. Сохраните метки `# LEAVE THIS LINE!`.
  В автовыбор входят Эстония, Польша, Германия, Нидерланды и Финляндия.
  Если фильтр не нашёл ни одного подходящего имени, автовыбор отклоняет соединение.
  Проверьте имена в подписке или выберите сервер вручную.
- Для ручного подключения скопируйте [default.yaml](MIHOMO/default.yaml) в клиент
  и замените `<ВВЕДИТЕ URL ПОДПИСКИ>` в `proxy-providers.prov.url` на ссылку
  с узлами в формате Mihomo. Ручной вариант допускает произвольные названия узлов
  и исключает из автовыбора имена с `Youtube` и `Россия #`.

В обоих вариантах проверка доступности запускается с интервалом 60 секунд,
таймаут составляет 3 секунды. В меню GROXSYNC можно выбрать автовыбор, конкретный
сервер или прямое подключение. YouTube следует за текущим выбором. Discord
использует собственную группу, в том числе для голосовых соединений.

Отдельный профиль WHITELIST есть только у Xray. В обычном режиме Mihomo
`whitelist.mrs` и `category-ru.mrs` дополняют друг друга и отправляют российские
сервисы, включая Госуслуги и ФНС, напрямую. Вместе с шаблоном обновите GeoSite
для получения новых российских доменов. Изменённые пути к четырём файлам кэша
позволяют загрузить списки заново без ручного удаления старых файлов.

DNS-запросы для `.ru` и `.рф` (`.xn--p1ai`) идут к Яндексу напрямую. Для узлов
подписки выделены прямые DNS-серверы. Для остальных запросов основной список
содержит Google и Cloudflare через выбранную группу GROXSYNC. Два сервиса
проверки подключения и `discord.media` получают реальные адреса вместо Fake-IP.

При ручной правке меняйте общие настройки сети, списки и правила в обоих файлах.
Тесты сравнивают эти разделы и проверяют приоритет маршрутов. Сохранённый
в панели шаблон обновляется отдельно.

---

## ✨ Преимущества

<details open>
<summary><b>🌎 Кастомный GeoIP — <a href="https://github.com/groxsync/groxsync-geoip">GitHub</a></b></summary>

Максимально уменьшенный geoip.dat — выпилено все, кроме кастомного списка `geoip:direct`, где:
- ➕ Русские/белорусские CIDR-диапазоны из трёх независимых геобаз: GeoLite2 (MaxMind), IPinfo, DB-IP
- ➕ Кастомный список IP-диапазонов "казенных" VK Company, Yandex, CDNVideo (включая их зарубежные активы)
- ➕ CIDR Apple Push-уведомлений (решение проблем с доставкой уведомлений на iOS устройствах)
- ➖ DIFF-исключение списков: [Re:filter](https://github.com/1andrevich/Re-filter-lists) + [Antifilter.Network](https://antifilter.network) (для разблокировки РКН-списков)
- ➖ DIFF-исключение Community-списков: [Re:filter](https://github.com/1andrevich/Re-filter-lists) + [Antifilter.Network](https://antifilter.network) + [Antifilter.Download](https://antifilter.download) (для проблемных/не работающих, НЕ заблокированных сервисов — 4pda, CloudFlare, аниме и др.)
- ➖ DIFF-исключение [зарубежных CDN-сервисов](https://github.com/PentiumB/CDN-RuleSet) + кастомный список Hetzner и ZeroCDN (а именно их CIDR стран нашего таргета)
- ➖ DIFF-исключение `0.0.0.0/8` из private списка (предотвращение утечки DNS на некоторых устройствах)

</details>

<details open>
<summary><b>🌐 Кастомный Geosite — <a href="https://github.com/groxsync/groxsync-geosite">GitHub</a></b></summary>

- **Обновленные списки сервисов** — максимально оптимизированы под этот роутинг + дедупликация
- **Минималистичный подход** — то, чего нет в конфиге роутинга, выпилено с корнем
- **Облегченные списки** — разгружают ядро от фильтрации мусора и include-редиректов

</details>

---

## 🗺 Что роутится в DEFAULT-версии

### 🔴 BLOCK (блокировка)

<table width="100%">
<thead><tr><th align="left">Что</th><th align="left">Зачем</th></tr></thead>
<tbody>
<tr><td>🚫 <b>Домены слежки Windows</b></td><td>Отключаем телеметрию и слежку за пользователями</td></tr>
<tr><td>🚫 <b>BitTorrent DHT</b></td><td>Известные публичные DHT-серверы, для экономии трафика вашего сервера и успокоения хостера</td></tr>
<tr><td>🚫 <b>Реклама VK Company</b></td><td>Отключаем рекламу в ВК Видео и ВК Музыке</td></tr>
</tbody>
</table>

### 🟢 DIRECT по умолчанию

<table width="100%">
<thead><tr><th align="left">Что</th><th align="left">Зачем</th></tr></thead>
<tbody>
<tr><td>✅ <b>Русские/белорусские</b> домены и CIDR</td><td>За исключением РКН-списков + РФ активов зарубежных CDN-сервисов</td></tr>
<tr><td>✅ <b>"Казенные" сервисы РФ и CDN</b></td><td>VK, OK, Mail.Ru, Яндекс, CDNVideo (включая зарубежные активы)</td></tr>
<tr><td>✅ <b>Обновления и пуши</b></td><td>Apple, Microsoft — корректная работа устройства + экономия трафика</td></tr>
<tr><td>✅ <b>Все банки РФ</b></td><td>Вытащены с сайта ЦБ РФ + собрано саморезолвингом, включая зарубежные домены</td></tr>
<tr><td>✅ <b>Игровые платформы</b></td><td>Steam, Epic Games, Blizzard, Riot Games, Escape from Tarkov, Origin. В Mihomo маршрут выбирается в группе «Игры».</td></tr>
<tr><td>✅ <b>Faceit</b></td><td>В Mihomo следует выбору группы «Игры»</td></tr>
<tr><td>✅ <b>Twitch</b></td><td>Экономия трафика сервера</td></tr>
<tr><td>✅ <b>Pinterest</b></td><td>Блокировка рекламы на сервисе</td></tr>
</tbody>
</table>

### 🔵 PROXY (через VPN)

<table width="100%">
<thead><tr><th align="left">Что</th><th align="left">Зачем</th></tr></thead>
<tbody>
<tr><td>🌐 <b>Google Play/Android</b></td><td>Борьба с ТСПУ и банами РКН</td></tr>
<tr><td>🌐 <b>YouTube</b></td><td>Борьба с ТСПУ и банами РКН</td></tr>
<tr><td>🌐 <b>Telegram</b></td><td>Борьба с ТСПУ и банами РКН</td></tr>
<tr><td>🌐 <b>GitHub</b></td><td>Борьба с ТСПУ и банами РКН</td></tr>
<tr><td>🌐 <b>Twitch-ads</b></td><td>Возвращаем полное качество (Source) стримов с блокировкой рекламы</td></tr>
<tr><td>🌐 <b>Весь остальной интернет</b></td><td>Все, чего нет в других списках, включая все зарубежные CDN</td></tr>
</tbody>
</table>

---

## 🇷🇺 DNS в профилях Xray

<table width="100%">
<thead><tr><th align="center">Назначение</th><th align="left">Сервер</th><th align="left">Зачем</th></tr></thead>
<tbody>
<tr><td align="center">🏠 Domestic (direct)</td><td><a href="https://dns.yandex.ru/">Яндекс DNS</a> <code>77.88.8.8</code></td><td>Разрешение имён для прямых соединений</td></tr>
<tr><td align="center">🌍 Remote (proxy)</td><td><a href="https://developers.google.com/speed/public-dns/">Google Public DNS</a> <code>8.8.8.8</code></td><td>Резолвинг-DNS для проксируемого трафика</td></tr>
</tbody>
</table>

---

## 🔌 Интеграция с панелями (ADDON_AUTOROUTING)

> [!NOTE]
> Готовые модули для автоматической инъекции роутинга в пользовательские подписки.
> Модули `subscription.py` монтируются в контейнер панели и автоматически подставляют актуальные geoip.dat/geosite.dat в подписки пользователей.

<table width="100%">
<thead><tr><th align="left">Панель</th><th align="left">Описание</th></tr></thead>
<tbody>
<tr><td><a href="https://github.com/hydraponique/3x-ui">🚀 3x-ui</a></td><td>Кастомный форк с встроенным GROXSYNC-роутингом, UI-выбором профиля и автообновлением geo-файлов</td></tr>
<tr><td><a href="ADDON_AUTOROUTING/Marzban/">Marzban</a></td><td><code>subscription.py</code> — один файл для JSON и Non-JSON подписок, тип роутинга через env var</td></tr>
<tr><td><a href="ADDON_AUTOROUTING/Marzneshin/">Marzneshin</a></td><td><code>subscription.py</code> — один файл для JSON и Non-JSON подписок, тип роутинга через env var</td></tr>
<tr><td><a href="ADDON_AUTOROUTING/Remnawave/">Remnawave</a></td><td>Контейнер для автообновления роутинга через API</td></tr>
</tbody>
</table>

---

## 🔄 Автообновление

> [!IMPORTANT]
> Конфиги автоматически обновляются при выходе новых релизов [GROXSYNC-geoip](https://github.com/groxsync/groxsync-geoip) и [GROXSYNC-geosite](https://github.com/groxsync/groxsync-geosite)

GitHub Actions:
- Проверяет теги апстрим-репозиториев
- Обновляет URL и таймстемпы в JSON-конфигах
- Генерирует base64-диплинки для Happ и INCY
- Проверяет маршруты и соответствие диплинков профилям до публикации
- Коммитит изменения автоматически

Для локальной проверки из корня репозитория выполните `py -3.10 -B -m unittest discover -s tests -v`.

## 🔗 Связанные проекты

- [GROXSYNC-geoip](https://github.com/groxsync/groxsync-geoip) — IP-диапазоны (geoip.dat)
- [GROXSYNC-geosite](https://github.com/groxsync/groxsync-geosite) — доменные списки (geosite.dat)

---

<div align="center">

> **Ставь ⭐** и не пропусти регулярные обновления для поддержания актуальности списков и оптимальной производительности

##### USDT TRC20: TMu3N2ZjK5omJ7n3WAj5MNCSM5querBXsR

##### Спасибо Всем за поддержку!
###### Сделано с ❤️ к свободному интернету!

</div>
