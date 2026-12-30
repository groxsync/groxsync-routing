# 🚀 GROXSYNC routing для Marzban

Один `subscription.py` для **любых** подписок (JSON и Non-JSON). Тип роутинга выбирается через переменную окружения.

## Установка

**1.** Скопируйте `subscription.py` на сервер:

```bash
curl -fLo /var/lib/marzban/subscription.py \
  https://raw.githubusercontent.com/groxsync/groxsync-routing/main/ADDON_AUTOROUTING/Marzban/subscription.py
```

**2.** Прилинкуйте файл в `docker-compose.yml` панели (`/opt/marzban/docker-compose.yml`):

```yaml
services:
  marzban:
    volumes:
      - /var/lib/marzban:/var/lib/marzban
      - /var/lib/marzban/subscription.py:/code/app/routers/subscription.py   # ← добавить
```

**3.** Настройте профиль через переменные окружения. При обновлении перенесите свои значения в переменные с префиксом `GROXSYNC_`. Без них модуль выберет `default`.

```yaml
    environment:
      GROXSYNC_ROUTING_SOURCE: "default"   # default | jsonsub | whitelist | custom
      # GROXSYNC_ROUTING_CUSTOM: "happ://..."  # только при source=custom
```

| Значение | Что отдаётся клиенту |
|---|---|
| `default` | Полный профиль с прямым маршрутом для RU/BY, игр и проверок IP **(по умолчанию)** |
| `jsonsub` | DNS, базы GeoIP и GeoSite, прямой маршрут для игр и проверок IP в профиле JSON-подписки |
| `whitelist` | Прямой маршрут для белых списков РФ, игр и проверок IP |
| `custom` | Ваша произвольная ссылка из `GROXSYNC_ROUTING_CUSTOM` |

**4.** Перезагрузите Marzban:

```bash
marzban restart
```

Готово! Happ-клиенты при следующей синхронизации подписки получат GROXSYNC-роутинг в заголовке `Routing:`.

## Как это работает

- `subscription.py` монтируется поверх оригинального файла Marzban.
- При отдаче подписки он подтягивает содержимое `.DEEPLINK`-файла из [groxsync-routing](https://github.com/groxsync/groxsync-routing) с **кешем 10 минут** — никаких блокирующих запросов на каждый ответ.
- Если GitHub недоступен — отдаётся последний успешный ответ. Если кеш пуст — заголовок просто не ставится (ничего не ломается).

## Обновление

Чтобы обновить `subscription.py` на свежую версию:

```bash
curl -fLo /var/lib/marzban/subscription.py \
  https://raw.githubusercontent.com/groxsync/groxsync-routing/main/ADDON_AUTOROUTING/Marzban/subscription.py
marzban restart
```
