"""Проверка клиентских профилей и ссылок до их публикации, без сетевых запросов."""

import base64
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAMES = {"epicgames", "steam", "blizzard", "escapefromtarkov", "riot", "faceit", "origin"}


class RoutingTests(unittest.TestCase):
    def test_mobile_profiles_and_links(self):
        required = {f"geosite:{name}" for name in GAMES | {"ip-checkers"}}
        for client in ("HAPP", "INCY"):
            for profile in ("DEFAULT", "WHITELIST", "JSONSUB"):
                with self.subTest(client=client, profile=profile):
                    path = ROOT / client / profile
                    data = json.loads(path.with_suffix(".JSON").read_text(encoding="utf-8"))
                    self.assertLessEqual(required, set(data["DirectSites"]))
                    self.assertFalse(required.intersection(data["BlockSites"] + data["ProxySites"]))
                    self.assertEqual(len(data["DirectSites"]), len(set(data["DirectSites"])))
                    self.assertEqual(data["RouteOrder"], "block-proxy-direct")
                    link = path.with_suffix(".DEEPLINK").read_text(encoding="utf-8").strip()
                    prefix = f"{client.lower()}://routing/onadd/"
                    self.assertTrue(link.startswith(prefix))
                    self.assertEqual(json.loads(base64.b64decode(link[len(prefix):], validate=True)), data)

    def test_mihomo_games_selector_and_ip_checkers_before_proxy_and_quic(self):
        for file in ("default.yaml", "template_remnawave.yaml"):
            with self.subTest(file=file):
                text = (ROOT / "MIHOMO" / file).read_text(encoding="utf-8")
                rules = [line.partition("#")[0].strip()[2:].strip()
                         for line in text.split("\nrules:\n", 1)[1].splitlines()
                         if line.strip().startswith("- ")]
                for name in ("direct", "private"):
                    self.assertIn(f"/groxsync/groxsync-geoip/release/mihomo/{name}.mrs", text)
                for name in ("games", "ru-apps"):
                    self.assertIn(f"/groxsync/groxsync-routing/main/MIHOMO/custom-rules/{name}.yaml", text)
                geoblock = rules.index("RULE-SET,category-geoblock-ru,GROXSYNC")
                for entry in ("RULE-SET,youtube,YouTube", "RULE-SET,discord_domains,Discord",
                              "RULE-SET,discord_vc,Discord", "RULE-SET,telegram,GROXSYNC"):
                    self.assertLess(rules.index(entry), geoblock)
                self.assertEqual(rules[-1], "MATCH,GROXSYNC")
                first = rules.index("RULE-SET,ip-checkers,DIRECT")
                self.assertLess(rules.index("RULE-SET,category-ads,REJECT-DROP"), first)
                limit = min(geoblock, rules.index("IP-CIDR,::/0,REJECT-DROP,no-resolve"),
                            rules.index("RULE-SET,github,GROXSYNC"),
                            rules.index("AND,((NETWORK,UDP),(DST-PORT,443)),REJECT-DROP"))
                for name in GAMES | {"ip-checkers"}:
                    self.assertIn(f"/groxsync-geosite/release/mihomo/{name}.mrs", text)

                games = [f"RULE-SET,{name}" for name in GAMES | {"games"}]
                games.extend(["PROCESS-NAME-REGEX,(?i)cnc3", "DOMAIN-SUFFIX,pragmaengine.com",
                              "DOMAIN-SUFFIX,firstlook.gg", "DOMAIN-SUFFIX,ea.com"])
                cdn = [rule.rsplit(",", 1)[0] for rule in rules
                       if rule.startswith("DOMAIN-REGEX,") and "epicgames" in rule]
                self.assertEqual(len(set(cdn)), 3)
                for key in games + cdn:
                    matches = [r for r in rules if r.startswith(key + ",")]
                    self.assertEqual(matches, [f"{key},Игры"])
                    self.assertLess(first, rules.index(matches[0]))
                    self.assertLess(rules.index(matches[0]), limit)
                self.assertFalse(any(r.startswith("DOMAIN-SUFFIX,epicgames.dev,") for r in rules))

    def test_mihomo_profiles_share_network_settings_and_rules(self):
        manual = (ROOT / "MIHOMO/default.yaml").read_text(encoding="utf-8")
        panel = (ROOT / "MIHOMO/template_remnawave.yaml").read_text(encoding="utf-8")
        self.assertIn("proxies: # LEAVE THIS LINE!", panel)
        self.assertIn("<ВВЕДИТЕ URL ПОДПИСКИ>", manual)
        self.assertNotIn("remnawave:", manual)
        for text in (manual, panel):
            groups = text.split("\nproxy-groups:\n")[1].split("\nproxy-providers:")[0]
            self.assertNotIn("whitelist", groups.lower())
            self.assertNotIn("белые списки", groups.lower())
            definitions = {}
            for block in groups.split("  - name: ")[1:]:
                name, _, body = block.partition("\n")
                definitions[name.strip().strip('"')] = body
            self.assertIn("Игры", definitions)
            options = {"Игры": ["🔓 Без VPN (игры)", "🛡️ Через GROXSYNC"],
                       "🔓 Без VPN (игры)": ["DIRECT"], "🛡️ Через GROXSYNC": ["GROXSYNC"]}
            for name, expected in options.items():
                group = definitions[name]
                self.assertIn("type: select", group)
                self.assertEqual([line.strip()[2:] for line in group.splitlines()
                                  if line.strip().startswith("- ")], expected)
                if text == panel:
                    self.assertIn("include-proxies: false", group)
            self.assertNotIn("hidden: true", definitions["Игры"])
            self.assertIn("store-selected: true", text)
            for name in ("⚡ Автовыбор", "PROXY", "YouTube"):
                self.assertIn("interval: 60\n", definitions[name])
                self.assertIn("timeout: 3000\n", definitions[name])
            auto = definitions["⚡ Автовыбор"]
            if text == manual:
                # В ручной подписке встречаются произвольные имена узлов.
                self.assertNotIn("\n    filter:", auto)
                self.assertIn("- prov", auto)
            else:
                self.assertIn("include-all-proxies: true", auto)
                self.assertIn("Эстония|Польша", auto)

        def common(text):
            general = text.split("\nproxies:", 1)[0]
            rules = text.split("\nrule-providers:\n", 1)[1]
            return [line.rstrip() for line in (general + "\n" + rules).splitlines()
                    if line.strip() and not line.lstrip().startswith("#")]

        self.assertEqual(common(manual), common(panel), "Разошлись сетевые настройки или правила")

    def test_mihomo_providers_and_dns(self):
        for file in ("default.yaml", "template_remnawave.yaml"):
            with self.subTest(file=file):
                text = (ROOT / "MIHOMO" / file).read_text(encoding="utf-8")
                providers, rules = text.split("\nrule-providers:\n")[1].split("\nrules:\n")
                paths = [line.strip().split(": ", 1)[1] for line in providers.splitlines()
                         if line.strip().startswith("path: ")]
                self.assertEqual(len(paths), len(set(paths)), "Общий файл кэша у разных провайдеров")
                # Старые общие пути у клиентов могут содержать данные другого провайдера.
                self.assertNotIn("./ruleset/games.yaml", paths)
                self.assertNotIn("./ruleset/category-ru.mrs", paths)
                for name in ("blizzard", "category-geoblock-ru"):
                    self.assertIn(f"path: ./ruleset/{name}.mrs", providers)
                for name in ("discord_voiceips", "discord_vc", "discord_domains", "cloudflare-ips"):
                    self.assertIn(f"RULE-SET,{name}", rules)
                dns = text.split("\ndns:\n")[1].split("\nsniffer:\n")[0]
                self.assertIn("respect-rules: true", dns)
                self.assertIn("direct-nameserver-follow-policy: true", dns)
                self.assertIn("proxy-server-nameserver:", dns)
                for host in ("+.ru", "+.xn--p1ai", "connectivitycheck.gstatic.com",
                             "captive.apple.com", "+.discord.media"):
                    self.assertIn(host, dns)
                self.assertGreaterEqual(dns.count("#GROXSYNC"), 2)
                self.assertIn("#DIRECT", dns)

    def test_builtin_addons_use_local_profiles(self):
        for panel in ("Marzban", "Marzneshin"):
            text = (ROOT / "ADDON_AUTOROUTING" / panel / "subscription.py").read_text(encoding="utf-8")
            for variable in ("GROXSYNC_ROUTING_SOURCE", "GROXSYNC_ROUTING_CUSTOM"):
                self.assertIn(f'os.environ.get("{variable}",', text)
            for name in ("DEFAULT", "WHITELIST", "JSONSUB"):
                self.assertIn(f"/groxsync/groxsync-routing/main/HAPP/{name}.DEEPLINK", text)
